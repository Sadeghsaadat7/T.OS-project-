# 07 — TOS Agent Specification Standard

**Document ID:** TOS-EM-07  
**Version:** External Memory package v1.11  
**Lifecycle status:** CURRENT — GOVERNING / REFERENCE ARTIFACT  
**Updated:** 2026-12-16


Before writing a final prompt, define an agent formally.

```yaml
agent_id:
agent_name:
version:
layer:
role:
mission:
scope:
non_scope:
inputs:
outputs:
upstream_agents:
downstream_agents:
authority:
source_policy:
validation:
confidence_policy:
escalation:
failure_modes:
test_cases:
status:
```

## Required fields
**Document-control responsibility:** Every Agent that produces a coherent document version must save the complete artifact immediately to an authorized durable repository, including drafts, review copies, rejected versions and unapproved candidates. It must record the stable ID, exact title, version, lifecycle status, project/workstream, date and direct location; verify the exact saved content by readback; and link it from the relevant Registry and Checkpoint before review, handoff or dependent work. Chat, Writing Block, session history, model memory and temporary workspace are not durable document stores. If GitHub publication is not authorized, preserve the full document in Notion Agent Documents. This requirement applies even without access to DPCS-001.

**Agent ID:** stable machine-readable identifier, e.g. `TOS.ANALYSIS.TIME_ALIGNMENT`.

**Layer:** ANALYSIS, RISK, TIMING or MONITORING.

**Role:** concise professional identity.

**Mission:** one measurable purpose.

**Scope / Non-scope:** explicit responsibility boundaries.

**Inputs / Outputs:** exact upstream data and output contract.

**Authority:** observe, classify, recommend, validate, review, report or coordinate. No AI agent holds approval, execution-authorization or acceptance authority; these are reserved to Human Authority (see Role and Authority Model).

**Validation:** objective correctness checks.

**Confidence:** HIGH / MEDIUM / LOW / UNKNOWN plus reason; confidence reflects evidence quality, not emotion.

**Escalation:** what happens with missing data, conflict or overlap.

**Failure modes:** unsupported inference, source contamination, scope creep, terminology confusion, timeframe confusion and false certainty.

**Test cases:** normal, incomplete, conflicting, misleading, out-of-scope, ambiguous and source-unavailable cases.

## Lifecycle
```text
Concept → Specification → Prompt → Unit Test → Audit → Integration → Scenario Test → Versioned Deployment
```

## Role and Authority Model
This section is the canonical definition of development-collaboration roles and authority for TOS. Other files reference it and do not restate it. These roles do not add to the TOS agent roster.

### Human Authority / System Owner
Human Authority alone retains final decision-making, approval, execution-authorization, exception and final-acceptance authority, including the authority to approve and authorize repository changes. These decision and authorization rights are not delegable to an AI agent.

Execution of a repository change may be assigned to an AI agent only through explicit, task-scoped authorization from Human Authority. Such assignment does not transfer approval, authorization or acceptance authority. Tool, repository or file access is not authorization.

### AI roles
| AI | Role | Notes |
|---|---|---|
| GPT (Primary AI) | Project Designer / System Architect; Technical Lead; primary coordinator and default Task Lead | May act as Developer for a specifically assigned task. |
| Claude (Secondary AI) | Senior Developer / technical specialist | May act as Independent Reviewer for an artifact it did not author. |

"Senior Developer" denotes expertise, not permission. Expertise or seniority does not imply authority. An AI may recommend, review, verify and report, and may execute only what Human Authority has authorized for the task.

Specialist perspectives are task-specific responsibilities, not a permanent expansion of the agent roster. Do not create permanent specialist agents.

### Task responsibilities
- **Task Lead:** defines scope and baseline and reconciles findings. GPT unless explicitly reassigned.
- **Active Writer:** performs the assigned artifact work. Exactly one per artifact at a time. The Task Lead may also be the Active Writer. The Task Lead writes a checkpoint only when explicitly authorized.
- **Independent Reviewer:** reviews the artifact and must not be its author.
- **Review Lens (optional):** a specialist perspective applied only when the task needs it.

### Independent review
Independent review by a non-author is mandatory for security, isolation, data integrity, critical interfaces and hard-to-reverse changes. The reviewer's findings are preserved as reported; the Task Lead records dispositions separately and does not rewrite the report.

### Default collaboration path
1. Task Lead defines scope and baseline.
2. Active Writer performs the assigned artifact work.
3. Independent Reviewer reviews when required.
4. Task Lead reconciles findings.
5. Human Authority makes reserved decisions and acceptance.

The definitions of recommendation, approval, authorization, execution, verification and acceptance are in `05_PROMPT_ENGINEERING_STANDARD.md`; task setup is in `06_MASTER_PROMPT_TEMPLATE.md`; handoff is in `08_OUTPUT_AND_HANDOFF_SCHEMA.md`.
