"""Offline, fail-closed E1 executor prototype for synthetic verification only.

This module deliberately does not browse URLs, invoke subprocesses, use a model,
or transmit handoffs. It is not a production-ready or CP-02-approved executor.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import xml.etree.ElementTree as ET


EXPECTED_REFERENCE_IDS = tuple(f"R{i:02}" for i in range(1, 12))
ELIGIBILITY_VALUES = (
    "ELIGIBLE",
    "ELIGIBLE WITH LIMITATIONS",
    "INELIGIBLE",
    "REQUIRES HUMAN DECISION",
)
TASK_RESULTS = ("PASS", "FAIL", "INCOMPLETE", "BLOCKED")
COM_CRITERIA = tuple(f"COM-{i:02}" for i in range(1, 14))
A1_CRITERIA = tuple(f"A1-AC-{i:02}" for i in range(1, 12))


class ExecutorError(Exception):
    """A fail-closed, user-readable execution error."""


def _canonical_json(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _git_blob_sha(data: bytes) -> str:
    header = f"blob {len(data)}\0".encode("ascii")
    return hashlib.sha1(header + data).hexdigest()


def _resolved_inside(root: Path, candidate: Path) -> Path:
    root_resolved = root.resolve(strict=True)
    if not root_resolved.is_dir():
        raise ExecutorError("approved input root is not a directory")
    raw = candidate if candidate.is_absolute() else root_resolved / candidate
    try:
        relative = raw.relative_to(root_resolved)
    except ValueError:
        raise ExecutorError(f"path escapes its approved root: {candidate}") from None
    cursor = root_resolved
    for part in relative.parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise ExecutorError(f"input path must not traverse a symlink: {candidate}")
    target = raw.resolve(strict=False)
    try:
        target.relative_to(root_resolved)
    except ValueError as exc:
        raise ExecutorError(f"path escapes its approved root: {candidate}") from exc
    if not target.exists() or not target.is_file():
        raise ExecutorError(f"input must be a regular file, not a symlink or directory: {candidate}")
    return target


def _install_process_guards() -> None:
    """Block common Python networking and process-launch audit events.

    This is application-level defense in depth only. It does not prove OS-level
    network denial or replace an externally enforced sandbox.
    """

    blocked_prefixes = ("socket.", "subprocess.", "http.client.")
    blocked_events = {"os.system", "os.spawn", "os.exec", "pty.spawn"}

    def guard(event: str, args: tuple[Any, ...]) -> None:
        del args
        if event in blocked_events or event.startswith(blocked_prefixes):
            raise PermissionError(f"E1 runtime policy blocked operation: {event}")

    sys.addaudithook(guard)


def verify_references(manifest: dict[str, Any], input_root: Path) -> list[dict[str, Any]]:
    references = manifest.get("references")
    if not isinstance(references, list):
        raise ExecutorError("manifest.references must be a list")
    by_id = {entry.get("reference_id"): entry for entry in references if isinstance(entry, dict)}
    if len(by_id) != len(references) or tuple(sorted(by_id)) != EXPECTED_REFERENCE_IDS:
        raise ExecutorError("preflight must contain exactly R01 through R11, once each")

    verified: list[dict[str, Any]] = []
    for ref_id in EXPECTED_REFERENCE_IDS:
        spec = by_id[ref_id]
        rel = spec.get("path")
        version = spec.get("expected_version")
        expected_sha = spec.get("expected_sha256")
        expected_blob = spec.get("expected_git_blob_sha")
        if not all(isinstance(v, str) and v.strip() for v in (rel, version, expected_sha, expected_blob)):
            raise ExecutorError(f"{ref_id} requires path, expected_version, expected_sha256 and expected_git_blob_sha")
        path = _resolved_inside(input_root, Path(rel))
        data = path.read_bytes()
        actual_sha, actual_blob = _sha256(data), _git_blob_sha(data)
        if actual_sha.lower() != expected_sha.lower() or actual_blob.lower() != expected_blob.lower():
            raise ExecutorError(f"{ref_id} content identity mismatch; preflight blocked")
        marker = spec.get("version_marker")
        status_marker = spec.get("status_marker")
        if ref_id != "R08" and not all(isinstance(v, str) and v.strip() for v in (marker, status_marker)):
            raise ExecutorError(f"{ref_id} requires explicit version_marker and status_marker")
        if marker:
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                raise ExecutorError(f"{ref_id} is not UTF-8 text but requires a version marker") from None
            if marker not in text:
                raise ExecutorError(f"{ref_id} expected version marker not found; preflight blocked")
        if status_marker:
            if "text" not in locals():
                try:
                    text = data.decode("utf-8")
                except UnicodeDecodeError:
                    raise ExecutorError(f"{ref_id} is not UTF-8 text but requires a status marker") from None
            if status_marker not in text:
                raise ExecutorError(f"{ref_id} expected status marker not found; preflight blocked")
        verified.append({
            "reference_id": ref_id,
            "path": rel,
            "expected_version": version,
            "content_access": "VERIFIED",
            "sha256": actual_sha,
            "git_blob_sha": actual_blob,
            "status": "VERIFIED" if status_marker else "IDENTITY VERIFIED; STATUS MARKER NOT CONFIGURED",
        })
        if "text" in locals():
            del text
    return verified


def _column_number(reference: str) -> int:
    match = re.fullmatch(r"([A-Z]+)[0-9]+", reference)
    if not match:
        raise ExecutorError(f"invalid workbook cell reference: {reference}")
    value = 0
    for char in match.group(1):
        value = value * 26 + ord(char) - 64
    return value


def read_registry_record(
    workbook_path: Path,
    *,
    sheet_name: str,
    header_row: int,
    record_id_column: str,
    record_id: str,
) -> dict[str, str]:
    """Read one exact row from an XLSX using only stdlib ZIP/XML readers.

    Formula cells, external links, macros, ambiguous record matches, and
    malformed/unsupported workbooks fail closed. Values are returned as raw
    displayed strings; formulas and inferred/cached values are not evaluated.
    """

    if header_row < 1 or not all((sheet_name, record_id_column, record_id)):
        raise ExecutorError("workbook mapping must name sheet, positive header row, ID column and record ID")
    try:
        archive = zipfile.ZipFile(workbook_path, "r")
    except (OSError, zipfile.BadZipFile) as exc:
        raise ExecutorError(f"registry workbook is unreadable: {exc}") from exc
    with archive:
        names = set(archive.namelist())
        if any(name.startswith("xl/externalLinks/") for name in names) or any(name.endswith("vbaProject.bin") for name in names):
            raise ExecutorError("external links or macros are not accepted in the registry workbook")
        for rel_name in (name for name in names if name.endswith(".rels")):
            rel_root = _xml(archive, rel_name)
            if any(el.attrib.get("TargetMode", "").lower() == "external" for el in rel_root):
                raise ExecutorError("external OOXML relationships are not accepted")
        wb = _xml(archive, "xl/workbook.xml")
        rels = _xml(archive, "xl/_rels/workbook.xml.rels")
        rel_map = {el.attrib["Id"]: el.attrib["Target"] for el in rels if el.tag.endswith("Relationship")}
        ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
              "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
        sheet_paths = {}
        for sheet in wb.findall("m:sheets/m:sheet", ns):
            rel_id = sheet.attrib.get(f"{{{ns['r']}}}id")
            target = rel_map.get(rel_id)
            if target:
                sheet_paths[sheet.attrib["name"]] = _normalize_zip_target(target)
        if sheet_name not in sheet_paths:
            raise ExecutorError(f"required worksheet not found: {sheet_name}")
        shared: list[str] = []
        if "xl/sharedStrings.xml" in names:
            shared_root = _xml(archive, "xl/sharedStrings.xml")
            shared = ["".join(t.text or "" for t in si.iter() if t.tag.endswith("}t")) for si in shared_root]
        sheet = _xml(archive, sheet_paths[sheet_name])
        rows = sheet.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row")
        row_by_num = {int(row.attrib["r"]): row for row in rows}
        if header_row not in row_by_num:
            raise ExecutorError("configured workbook header row is missing")
        headers = _row_values(row_by_num[header_row], shared)
        if record_id_column not in headers.values():
            raise ExecutorError("configured Registry ID column is not present in the header row")
        id_col = next(col for col, name in headers.items() if name == record_id_column)
        matches = []
        for row_no, row in row_by_num.items():
            if row_no <= header_row:
                continue
            values = _row_values(row, shared)
            if values.get(id_col, "").strip() == record_id:
                matches.append(values)
        if len(matches) != 1:
            raise ExecutorError(f"expected exactly one Registry record {record_id}; found {len(matches)}")
        return {headers[col]: value for col, value in matches[0].items() if col in headers}


def _xml(archive: zipfile.ZipFile, name: str) -> ET.Element:
    try:
        data = archive.read(name)
    except KeyError as exc:
        raise ExecutorError(f"registry workbook is missing required OOXML part: {name}") from exc
    if b"<!DOCTYPE" in data.upper() or b"<!ENTITY" in data.upper():
        raise ExecutorError("DTD/entity declarations are not supported")
    try:
        return ET.fromstring(data)
    except ET.ParseError as exc:
        raise ExecutorError(f"malformed OOXML part {name}: {exc}") from exc


def _normalize_zip_target(target: str) -> str:
    target = target.replace("\\", "/")
    if target.startswith("/"):
        result = target.lstrip("/")
    else:
        result = "xl/" + target
    parts: list[str] = []
    for part in result.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if not parts:
                raise ExecutorError("workbook relationship escapes the OOXML package")
            parts.pop()
        else:
            parts.append(part)
    return "/".join(parts)


def _row_values(row: ET.Element, shared: list[str]) -> dict[str, str]:
    values: dict[str, str] = {}
    for cell in row.findall("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c"):
        ref = cell.attrib.get("r", "")
        col_match = re.match(r"[A-Z]+", ref)
        if not col_match:
            raise ExecutorError(f"invalid cell reference: {ref}")
        col = col_match.group(0)
        if cell.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}f") is not None:
            raise ExecutorError(f"formula cell {ref} is unsupported; cached values are not trusted")
        value = cell.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}v")
        typ = cell.attrib.get("t")
        if typ == "s" and value is not None:
            try:
                text = shared[int(value.text or "")]
            except (ValueError, IndexError):
                raise ExecutorError(f"invalid shared-string index at {ref}") from None
        elif typ == "inlineStr":
            text = "".join(t.text or "" for t in cell.iter() if t.tag.endswith("}t"))
        elif typ in (None, "str", "b"):
            text = "" if value is None else (value.text or "")
        else:
            raise ExecutorError(f"unsupported cell type {typ!r} at {ref}")
        values[col] = text
    return values


def build_synthetic_record(
    manifest: dict[str, Any],
    verified_references: list[dict[str, Any]],
    registry_row: dict[str, str],
) -> dict[str, Any]:
    """Build a synthetic-only sample of the required A1 result contract.

    The generated record remains INCOMPLETE and REQUIRES HUMAN DECISION. It
    makes no source-access, playback, integrity, eligibility, G1 or handoff claim.
    """

    task = manifest.get("task")
    if not isinstance(task, dict) or task.get("task_id") != "TOS-INTSEC-UC01-A1-SR-001":
        raise ExecutorError("synthetic task identity is missing or incorrect")
    criteria = []
    for criterion_id in (*COM_CRITERIA, *A1_CRITERIA):
        criteria.append({
            "criterion_id": criterion_id,
            "result": "INCOMPLETE",
            "evidence_reference": None,
            "rationale": "Synthetic contract sample only; no A1 source evidence has been assessed.",
            "not_applicable_reason": None,
        })
    return {
        "schema": "tos.uc01.a1.source-inventory-reconciliation/0.1",
        "run_mode": "SYNTHETIC_CONTRACT_SAMPLE",
        "task": task,
        "candidate": {
            "candidate_reference": "SU-CAND-01",
            "registry_record": "57",
            "registry_metadata": registry_row,
            "operational_source_unit_selected": False,
        },
        "preflight": {"result": "PASS", "references": verified_references},
        "source_observations": {
            "page_accessibility": "UNVERIFIED",
            "media_playback": "UNVERIFIED",
            "media_integrity": "UNVERIFIED",
            "human_observer_evidence": "NOT SUPPLIED",
        },
        "eligibility_disposition": "REQUIRES HUMAN DECISION",
        "eligibility_rationale": "Synthetic sample only; this executor does not decide source eligibility.",
        "task_acceptance_result": "INCOMPLETE",
        "operational_status": "NOT RUN",
        "handoff_disposition": "NOT SENT / PENDING HUMAN AUTHORITY",
        "criteria_result_ledger": criteria,
        "g1_decision": "NOT MADE",
        "a2_transfer": "NOT AUTHORIZED",
        "production_authorization": "NOT GRANTED",
    }


def write_output(output_root: Path, record: dict[str, Any]) -> Path:
    if output_root.is_symlink():
        raise ExecutorError("output root must not be a symlink")
    root = output_root.resolve(strict=True)
    if not root.is_dir():
        raise ExecutorError("output root is not a directory")
    output = root / "synthetic_contract_sample.json"
    if output.exists() or output.is_symlink():
        raise ExecutorError("refusing to overwrite an existing output")
    data = _canonical_json(record)
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    fd = os.open(output, flags, 0o600)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
    except Exception:
        try:
            output.unlink(missing_ok=True)
        finally:
            raise
    return output


def execute_synthetic(manifest_path: Path, input_root: Path, output_root: Path) -> Path:
    """Verify a supplied synthetic bundle and emit one incomplete sample record."""

    _install_process_guards()
    if not input_root.is_dir() or not output_root.is_dir():
        raise ExecutorError("input and output roots must already exist")
    in_resolved, out_resolved = input_root.resolve(strict=True), output_root.resolve(strict=True)
    if in_resolved == out_resolved or in_resolved in out_resolved.parents or out_resolved in in_resolved.parents:
        raise ExecutorError("input and output roots must be disjoint")
    manifest_real = _resolved_inside(in_resolved, manifest_path)
    try:
        manifest = json.loads(manifest_real.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ExecutorError(f"manifest is unreadable or invalid JSON: {exc}") from exc
    references = verify_references(manifest, in_resolved)
    mapping = manifest.get("registry_workbook")
    if not isinstance(mapping, dict):
        raise ExecutorError("registry_workbook mapping is required")
    workbook_spec = next(item for item in manifest["references"] if item["reference_id"] == "R08")
    workbook_path = _resolved_inside(in_resolved, Path(workbook_spec["path"]))
    row = read_registry_record(
        workbook_path,
        sheet_name=mapping.get("sheet_name", ""),
        header_row=mapping.get("header_row", 0),
        record_id_column=mapping.get("record_id_column", ""),
        record_id=mapping.get("record_id", "57"),
    )
    record = build_synthetic_record(manifest, references, row)
    record["run"] = {
        "run_id": hashlib.sha256(os.urandom(32)).hexdigest()[:16],
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "executor": "TOS-E1-Prototype/0.1",
        "runtime": f"Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
        "limitations": [
            "Application-level network/process guards are not OS-enforced egress controls.",
            "This is not an approved CP-02 environment and not an actual A1 run.",
            "No source URL was accessed and no eligibility or G1 decision was made.",
        ],
    }
    return write_output(out_resolved, record)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Offline synthetic E1 contract-sample runner")
    parser.add_argument("--mode", choices=("synthetic",), required=True,
                        help="Only synthetic mode exists; actual A1 is deliberately unavailable")
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--input-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        output = execute_synthetic(args.manifest, args.input_root, args.output_root)
    except (ExecutorError, OSError, PermissionError) as exc:
        print(json.dumps({"result": "BLOCKED", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps({"result": "INCOMPLETE", "output": str(output)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

