from __future__ import annotations

import hashlib
import contextlib
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

import e1_executor as e1


def make_xlsx(path: Path, rows: list[list[str]]) -> None:
    def cell(col: int, row: int, value: str) -> str:
        letter = chr(64 + col)
        return f'<c r="{letter}{row}" t="inlineStr"><is><t>{value}</t></is></c>'

    sheet_rows = []
    for i, values in enumerate(rows, 1):
        cells = "".join(cell(j, i, value) for j, value in enumerate(values, 1))
        sheet_rows.append(f'<row r="{i}">{cells}</row>')
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>')
        archive.writestr("xl/workbook.xml", '''<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Registry" sheetId="1" r:id="rId1"/></sheets></workbook>''')
        archive.writestr("xl/_rels/workbook.xml.rels", '''<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/></Relationships>''')
        archive.writestr("xl/worksheets/sheet1.xml", '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>' + "".join(sheet_rows) + "</sheetData></worksheet>")


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


class ExecutorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.inputs = self.root / "inputs"
        self.outputs = self.root / "outputs"
        self.inputs.mkdir()
        self.outputs.mkdir()
        make_xlsx(self.inputs / "registry.xlsx", [["Record", "Title", "URL"], ["SYN-REC-001", "Synthetic title", "https://invalid.example/synthetic"]])
        refs = []
        for i in range(1, 12):
            rid = f"R{i:02}"
            rel = "registry.xlsx" if i == 8 else f"{rid}.md"
            path = self.inputs / rel
            if i != 8:
                path.write_text(f"# Synthetic source {rid}\nVersion: 1.0\nStatus: ACCEPTED\n", encoding="utf-8")
            data = path.read_bytes()
            refs.append({
                "reference_id": rid,
                "path": rel,
                "expected_version": "1.0",
                "expected_sha256": hashlib.sha256(data).hexdigest(),
                "expected_git_blob_sha": git_blob_sha(data),
                **({"version_marker": "Version: 1.0", "status_marker": "Status: ACCEPTED"} if i != 8 else {}),
            })
        self.manifest = {
            "task": {"task_id": "TOS-INTSEC-UC01-A1-SR-001", "version": "1.0", "scope": "SYNTHETIC TEST ONLY"},
            "synthetic_identity": {
                "task_id": "SYN-TASK-001",
                "candidate_reference": "SYN-CAND-001",
                "registry_record": "SYN-REC-001",
            },
            "references": refs,
            "registry_workbook": {"sheet_name": "Registry", "header_row": 1, "record_id_column": "Record"},
        }
        (self.inputs / "manifest.json").write_text(json.dumps(self.manifest), encoding="utf-8")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_preflight_requires_exactly_eleven_unique_references(self) -> None:
        self.manifest["references"].pop()
        with self.assertRaisesRegex(e1.ExecutorError, "exactly R01 through R11"):
            e1.verify_references(self.manifest, self.inputs)

    def test_preflight_checks_both_sha_identities(self) -> None:
        self.manifest["references"][0]["expected_sha256"] = "0" * 64
        with self.assertRaisesRegex(e1.ExecutorError, "content identity mismatch"):
            e1.verify_references(self.manifest, self.inputs)

    def test_registry_reader_extracts_one_exact_row(self) -> None:
        row = e1.read_registry_record(self.inputs / "registry.xlsx", sheet_name="Registry", header_row=1,
                                      record_id_column="Record", record_id="SYN-REC-001")
        self.assertEqual(row, {"Record": "SYN-REC-001", "Title": "Synthetic title", "URL": "https://invalid.example/synthetic"})

    def test_synthetic_output_uses_explicit_fixture_identities(self) -> None:
        refs = e1.verify_references(self.manifest, self.inputs)
        row = e1.read_registry_record(self.inputs / "registry.xlsx", sheet_name="Registry", header_row=1,
                                      record_id_column="Record", record_id="SYN-REC-001")
        sample = e1.build_synthetic_record(self.manifest, refs, row)
        self.assertEqual(sample["task"]["task_id"], "SYN-TASK-001")
        self.assertEqual(sample["candidate"]["candidate_reference"], "SYN-CAND-001")
        self.assertEqual(sample["candidate"]["registry_record"], "SYN-REC-001")

    def test_synthetic_identity_is_required_and_namespaced(self) -> None:
        refs = e1.verify_references(self.manifest, self.inputs)
        row = e1.read_registry_record(self.inputs / "registry.xlsx", sheet_name="Registry", header_row=1,
                                      record_id_column="Record", record_id="SYN-REC-001")
        missing = dict(self.manifest)
        missing.pop("synthetic_identity")
        with self.assertRaisesRegex(e1.ExecutorError, "explicit synthetic_identity"):
            e1.build_synthetic_record(missing, refs, row)
        invalid = {**self.manifest, "synthetic_identity": {
            **self.manifest["synthetic_identity"], "registry_record": "REG-0001"
        }}
        with self.assertRaisesRegex(e1.ExecutorError, "SYN-REC-"):
            e1.build_synthetic_record(invalid, refs, row)
        mismatched = {**self.manifest, "synthetic_identity": {
            **self.manifest["synthetic_identity"], "registry_record": "SYN-REC-999"
        }}
        with self.assertRaisesRegex(e1.ExecutorError, "does not match synthetic_identity"):
            e1.build_synthetic_record(mismatched, refs, row)

    def test_registry_reader_fails_closed_on_duplicate_record(self) -> None:
        path = self.inputs / "duplicate.xlsx"
        make_xlsx(path, [["Record", "Title"], ["SYN-REC-001", "A"], ["SYN-REC-001", "B"]])
        with self.assertRaisesRegex(e1.ExecutorError, "found 2"):
            e1.read_registry_record(path, sheet_name="Registry", header_row=1, record_id_column="Record", record_id="SYN-REC-001")

    def test_registry_reader_rejects_formula_cells(self) -> None:
        path = self.inputs / "formula.xlsx"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("xl/workbook.xml", '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Registry" sheetId="1" r:id="rId1"/></sheets></workbook>')
            archive.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="worksheets/sheet1.xml"/></Relationships>')
            archive.writestr("xl/worksheets/sheet1.xml", '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData><row r="1"><c r="A1" t="inlineStr"><is><t>Record</t></is></c></row><row r="2"><c r="A2"><f>1+1</f><v>2</v></c></row></sheetData></worksheet>')
        with self.assertRaisesRegex(e1.ExecutorError, "formula cell"):
            e1.read_registry_record(path, sheet_name="Registry", header_row=1, record_id_column="Record", record_id="2")

    def test_registry_reader_rejects_external_relationships(self) -> None:
        path = self.inputs / "external.xlsx"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("xl/workbook.xml", '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Registry" sheetId="1" r:id="rId1"/></sheets></workbook>')
            archive.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="https://example.invalid/sheet.xml" TargetMode="External"/></Relationships>')
        with self.assertRaisesRegex(e1.ExecutorError, "external OOXML relationships"):
            e1.read_registry_record(path, sheet_name="Registry", header_row=1, record_id_column="Record", record_id="SYN-REC-001")

    def test_synthetic_run_writes_incomplete_record_and_preserves_inputs(self) -> None:
        before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in self.inputs.iterdir() if p.is_file()}
        output = e1.execute_synthetic(self.inputs / "manifest.json", self.inputs, self.outputs)
        record = json.loads(output.read_text(encoding="utf-8"))
        after = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in self.inputs.iterdir() if p.is_file()}
        self.assertEqual(before, after)
        self.assertEqual(record["task_acceptance_result"], "INCOMPLETE")
        self.assertEqual(record["eligibility_disposition"], "REQUIRES HUMAN DECISION")
        self.assertEqual(len(record["criteria_result_ledger"]), 24)
        self.assertEqual(record["task"]["task_id"], "SYN-TASK-001")
        self.assertEqual(record["candidate"]["candidate_reference"], "SYN-CAND-001")
        self.assertEqual(record["candidate"]["registry_record"], "SYN-REC-001")
        self.assertEqual(record["candidate"]["registry_metadata"]["Record"], "SYN-REC-001")
        self.assertEqual(record["run"]["executor"], "TOS-E1-Prototype/0.3")
        self.assertEqual(record["source_observations"]["page_accessibility"], "UNVERIFIED")
        self.assertEqual(record["handoff_disposition"], "NOT SENT / PENDING HUMAN AUTHORITY")

    def test_refuses_overwrite(self) -> None:
        output = self.outputs / "synthetic_contract_sample.json"
        output.write_text("owned", encoding="utf-8")
        with self.assertRaisesRegex(e1.ExecutorError, "refusing to overwrite"):
            e1.write_output(self.outputs, {"ok": True})
        self.assertEqual(output.read_text(encoding="utf-8"), "owned")

    def test_path_traversal_is_rejected(self) -> None:
        self.manifest["references"][0]["path"] = "../outside.md"
        with self.assertRaisesRegex(e1.ExecutorError, "escapes"):
            e1.verify_references(self.manifest, self.inputs)

    def test_only_synthetic_mode_is_exposed(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                e1.main(["--mode", "actual", "--manifest", "manifest.json", "--input-root", ".", "--output-root", "."])

    def test_python_network_creation_is_blocked_by_process_guard(self) -> None:
        e1._install_process_guards()
        import socket
        with self.assertRaisesRegex(PermissionError, "blocked operation"):
            socket.socket()

    def test_metadata_states_preserve_conflicts_and_refuse_inference(self) -> None:
        conflict = e1.classify_metadata_field(
            state="CONFLICTING", value=["synthetic-A", "synthetic-B"],
            evidence_reference="SYN-EVID-01", rationale="Synthetic sources disagree.",
        )
        self.assertEqual(conflict["value"], ["synthetic-A", "synthetic-B"])
        unknown = e1.classify_metadata_field(state="UNKNOWN", rationale="No fixture evidence.")
        self.assertIsNone(unknown["value"])
        with self.assertRaisesRegex(e1.ExecutorError, "must not be populated"):
            e1.classify_metadata_field(state="UNVERIFIED", value="guessed", rationale="Guess")

    def test_exact_field_reconciliation_preserves_matches_conflicts_and_missing(self) -> None:
        mappings = [
            {"field_id": "TITLE", "candidate_key": "title", "registry_key": "Original Title",
             "candidate_evidence": "SYN-CAND-01", "registry_evidence": "SYN-REG-01"},
            {"field_id": "URL", "candidate_key": "url", "registry_key": "Direct Video URL",
             "candidate_evidence": "SYN-CAND-02", "registry_evidence": "SYN-REG-02"},
            {"field_id": "DURATION", "candidate_key": "duration", "registry_key": "Duration",
             "candidate_evidence": "SYN-CAND-03", "registry_evidence": "SYN-REG-03"},
        ]
        results = e1.reconcile_exact_fields(
            {"title": "Exact title", "url": "https://example.invalid/a"},
            {"Original Title": "Exact title", "Direct Video URL": "https://example.invalid/b"},
            mappings,
        )
        self.assertEqual([r["state"] for r in results], ["MATCH", "CONFLICT", "MISSING"])
        discrepancy = e1.make_discrepancy_record(results[1], discrepancy_id="SYN-DISC-01")
        self.assertEqual(discrepancy["competing_values"][0]["value"], "https://example.invalid/a")
        self.assertEqual(discrepancy["competing_values"][1]["value"], "https://example.invalid/b")
        self.assertEqual(discrepancy["status"], "UNRESOLVED")
        with self.assertRaisesRegex(e1.ExecutorError, "requires a conflicting"):
            e1.make_discrepancy_record(results[0], discrepancy_id="SYN-DISC-02")

    def test_observer_record_requires_exact_url_timezone_and_allowed_scope(self) -> None:
        supplied = {
            "url": "https://example.invalid/synthetic", "observer_id": "SYN-OBSERVER-01",
            "observed_at": "2026-12-02T12:00:00+03:30", "method": "synthetic fixture",
            "visible_result": "synthetic placeholder", "evidence_reference": "SYN-EVID-01",
        }
        checked = e1.validate_observer_record(supplied, authorized_url=supplied["url"])
        self.assertEqual(checked["page_accessibility"], "UNVERIFIED")
        self.assertEqual(checked["media_playback"], "UNVERIFIED")
        with self.assertRaisesRegex(e1.ExecutorError, "timezone offset"):
            e1.validate_observer_record({**supplied, "observed_at": "2026-12-02T12:00:00"}, authorized_url=supplied["url"])
        with self.assertRaisesRegex(e1.ExecutorError, "prohibited activity"):
            e1.validate_observer_record({**supplied, "performed_prohibited_activity": True}, authorized_url=supplied["url"])
        with self.assertRaisesRegex(e1.ExecutorError, "exactly match"):
            e1.validate_observer_record({**supplied, "url": "https://example.invalid/other"}, authorized_url=supplied["url"])

    def test_criteria_ledger_requires_complete_unique_traceable_ids(self) -> None:
        ledger = [{
            "criterion_id": criterion, "result": "INCOMPLETE", "evidence_reference": None,
            "rationale": "Synthetic only.", "not_applicable_reason": None,
        } for criterion in (*e1.COM_CRITERIA, *e1.A1_CRITERIA)]
        self.assertEqual(len(e1.validate_criteria_ledger(ledger)), 24)
        with self.assertRaisesRegex(e1.ExecutorError, "exactly once"):
            e1.validate_criteria_ledger(ledger[:-1])
        with self.assertRaisesRegex(e1.ExecutorError, "exactly once"):
            e1.validate_criteria_ledger([{**ledger[0], "criterion_id": []}, *ledger[1:]])
        with self.assertRaisesRegex(e1.ExecutorError, "evidence reference"):
            e1.validate_criteria_ledger([{**item, "result": "PASS"} if i == 0 else item for i, item in enumerate(ledger)])

    def test_output_contract_detects_missing_fields_and_status_conflation(self) -> None:
        refs = e1.verify_references(self.manifest, self.inputs)
        row = e1.read_registry_record(self.inputs / "registry.xlsx", sheet_name="Registry", header_row=1,
                                      record_id_column="Record", record_id="SYN-REC-001")
        sample = e1.build_synthetic_record(self.manifest, refs, row)
        self.assertIs(e1.validate_synthetic_output(sample), sample)
        with self.assertRaisesRegex(e1.ExecutorError, "missing required fields"):
            e1.validate_synthetic_output({key: value for key, value in sample.items() if key != "g1_decision"})
        with self.assertRaisesRegex(e1.ExecutorError, "must remain separate"):
            e1.validate_synthetic_output({**sample, "task_acceptance_result": sample["eligibility_disposition"]})

    def test_reproducibility_payload_ignores_only_declared_run_identifiers(self) -> None:
        first = {"payload": {"finding": "same"}, "run": {"run_id": "a", "created_at_utc": "t1", "runtime": "Python 3.13"}}
        second = {"payload": {"finding": "same"}, "run": {"run_id": "b", "created_at_utc": "t2", "runtime": "Python 3.13"}}
        self.assertEqual(e1.reproducibility_payload(first), e1.reproducibility_payload(second))
        changed = {"payload": {"finding": "different"}, "run": second["run"]}
        self.assertNotEqual(e1.reproducibility_payload(first), e1.reproducibility_payload(changed))


if __name__ == "__main__":
    unittest.main(verbosity=2)

