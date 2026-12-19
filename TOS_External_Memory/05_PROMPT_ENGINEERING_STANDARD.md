# 05 — TOS Prompt Engineering Standard

**Document ID:** TOS-EM-05  
**Version:** External Memory package v1.12  
**Lifecycle status:** CURRENT — GOVERNING / REFERENCE ARTIFACT  
**Updated:** 2026-12-19


This standard consolidates the seven-page handwritten prompt-engineering notes supplied for the project.

## 1. Core principles
- **Be Clear and Direct:** state exactly what the agent must do.
- **Context and Why:** explain project context, purpose and constraints.
- **Do / Don't:** explicitly define allowed and prohibited behavior.
- **Output Format:** define fields, structure and data expectations.
- **Assign a Role:** give the agent a professional identity appropriate to the task.
- **Role Prompting:** use role to constrain behavior, expertise and responsibility.
- **System Prompt:** define persistent mission, rules, boundaries, validation and output behavior.
- **Use Example:** demonstrate desired behavior when the task is subtle.
- **Few-shot:** use several high-quality examples when pattern learning is useful.
- **Zero-shot:** use when the task can be specified precisely without examples.
- **Separate Data:** keep instructions and research data clearly separated.
- **XML Tags:** use semantic sections to improve prompt structure.

## 2. Reliability principles

### Chain of Thought
Step-by-step reasoning can help internally, but TOS should not require disclosure of private chain-of-thought. Instead require structured reasoning summaries, evidence, validation and uncertainty.

### Allow “I don't know”
Agents must be allowed to report unknown, insufficient evidence, inaccessible source, conflicting evidence or need for review.

### Hallucination awareness
Never invent facts, sources, timestamps, quotations, definitions, relationships or missing data.

### Outcome-first
Define the desired result before describing the process.

### Fact vs Interpretation vs Assumption
- **Fact:** directly observed/sourced.
- **Interpretation:** analytical meaning assigned to facts.
- **Assumption:** temporary premise used because evidence is incomplete.

## 3. Anatomy of a great prompt
Base structure from the notes:
1. Role
2. Context
3. Instruction
4. Format
5. Example
6. Iterate

TOS extension:
7. Mission / Goal
8. Inputs
9. Rules
10. Do / Don't
11. Source Policy
12. Validation
13. Handoff
14. Version

## 4. GCAO+V
- **G — Goal:** what must ultimately be achieved?
- **C — Context:** what background and constraints are required?
- **A — Action:** what exactly should the agent do?
- **O — Output:** what must it return and in what format?
- **V — Validation:** how will correctness be checked?

## 5. Canonical TOS prompt architecture
```text
1. Identity
2. Role
3. Mission / Goal
4. Context
5. Inputs
6. Action
7. Rules
8. Do / Don't
9. Source Policy
10. Validation
11. Output Format
12. Handoff
13. Iteration / Escalation
14. Version
```

## 6. Prompt iteration
```text
Draft → Test → Observe failure → Identify ambiguity → Improve → Retest → Version
```

Prompt changes should be driven by observed failures, not random rewriting.

## 7. Prompt improver
A prompt-improver agent may improve clarity, ordering and ambiguity while preserving project intent, scope, non-negotiable rules, output contract and source policy. It must not introduce new domain assumptions.

## 8. Collaboration and governance
Role and authority definitions are canonical in `07_AGENT_SPECIFICATION.md`; this standard does not restate them. Task setup follows `06_MASTER_PROMPT_TEMPLATE.md`; handoffs follow `08_OUTPUT_AND_HANDOFF_SCHEMA.md`.

**Mandatory document preservation:** Every coherent, identifiable document version produced by an agent—including notes, drafts, review copies, rejected versions and unapproved candidates—must be saved in full to an authorized durable repository immediately. No output may remain only in chat, a Writing Block, session history, model memory or temporary workspace. Record its stable ID, title, version, lifecycle status, project/workstream, date and direct location. Read back and verify the exact saved version, then link it from the Project Registry and Current Checkpoint before review, handoff, session closeout or dependent work. If GitHub publication is not authorized, preserve the complete text in Notion Agent Documents and mark GitHub publication pending. This rule applies even if DPCS-001 is inaccessible; its detailed procedure is [DPCS-001 v1.2 — accepted/current (Notion record)](https://app.notion.com/p/4391bbfad5e88183a51fde63da63bc2f); [canonical GitHub file](https://github.com/Sadeghsaadat7/T.OS-project-/blob/main/Cross_Project_Governance/DPCS-001_v1.2.md).

Prompts, reviews and reports must keep these states distinct. None implies the next.
- **Recommendation:** an option is proposed.
- **Approval:** Human Authority decides to adopt a design, proposal or content.
- **Authorization:** Human Authority permits a defined, task-scoped action (what, target, limits).
- **Execution:** the action is actually performed.
- **Verification:** the result is checked against evidence or criteria.
- **Acceptance:** Human Authority formally accepts the result.

AI recommendations, reviews and verification reports are inputs. They are not Human Authority approval, execution authorization or acceptance, and a prompt must not state or imply that a later state occurred because an earlier one did.

Define acceptance criteria as testable conditions, each with the evidence that will show it is met.
