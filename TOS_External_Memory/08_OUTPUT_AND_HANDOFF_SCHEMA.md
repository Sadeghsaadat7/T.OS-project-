# 08 — Output, Evidence and Handoff Standard

**Document ID:** TOS-EM-08  
**Version:** External Memory package v1.12  
**Lifecycle status:** CURRENT — GOVERNING / REFERENCE ARTIFACT  
**Updated:** 2026-12-19


## Recommended structured result
```xml
<agent_result>
  <status>COMPLETE|PARTIAL|BLOCKED|CONFLICT</status>
  <facts>...</facts>
  <interpretation>...</interpretation>
  <assumptions>...</assumptions>
  <evidence>...</evidence>
  <confidence>
    <level>HIGH|MEDIUM|LOW|UNKNOWN</level>
    <reason>...</reason>
  </confidence>
  <conclusion>...</conclusion>
  <validation>
    <passed>...</passed>
    <failed>...</failed>
    <unresolved>...</unresolved>
  </validation>
  <handoff>
    <next_agent>...</next_agent>
    <required_inputs>...</required_inputs>
    <warnings>...</warnings>
  </handoff>
</agent_result>
```

## Evidence record
```yaml
claim_id:
claim:
source:
source_type:
title:
date:
url:
timestamp:
evidence:
status:
confidence:
notes:
```

## Handoff must state
1. What was determined.
2. What remains unknown.
3. Evidence supporting the result.
4. What the next agent is expected to do.
5. What must not be reinterpreted without evidence.
6. For every produced document: stable ID, exact title, version, lifecycle status, project/workstream, date, direct durable-repository location, and whether the exact saved content was read back and verified. A handoff is blocked if a coherent document remains chat-only. If GitHub publication is unauthorized, provide the full Notion Agent Documents link and record publication as pending.

## Machine vs human output
Use structured XML/JSON/YAML for agent-to-agent transfer and Markdown for human-readable reports. Important artifacts may contain both.

## Validation questions
- Was the task completed?
- Were required inputs available?
- Were sources valid?
- Were boundaries respected?
- Were contradictions found?
- What remains unresolved?

## Collaboration task handoff
Used when work passes between collaborators (see `07_AGENT_SPECIFICATION.md`). A handoff is self-contained: the receiver must not need a prior chat to act on it.

Compact task handoff:
```yaml
project:
workstream:
agent_chat_name:          # unique
artifact:                 # stable document ID, exact title, version, lifecycle status
artifact_location:        # direct Notion/GitHub durable location
artifact_readback:        # VERIFIED / NOT VERIFIED / BLOCKED
publication_status:       # PUBLISHED / NOT AUTHORIZED / PENDING / NOT APPLICABLE
current_state:            # use the project's existing status terms
completed_work_and_evidence:
open_issues_and_blockers:
allowed_actions:
prohibited_actions:
authorization:            # task-scoped: actions, targets, limits
next_authorized_action:   # exactly one
```

Extended repository handoff (add only when repository work is involved):
```yaml
repository:
branch:
commit:                   # baseline and, if different, working commit
artifact_identity:        # path and blob SHA, before and after
worktree_or_path:
review_status:
```

Rules:
- Authorization is task-scoped. It does not transfer automatically to a receiving agent and is not inherited through handoff; the receiver acts only on authorization stated in the handoff or given afresh by Human Authority. If none is stated, treat the action as not authorized.
- If a required source or fact cannot be verified, record `UNVERIFIED` with what was attempted; do not substitute an assumption.
- State exactly one next authorized action.
- Stop and report, rather than proceed, on a baseline mismatch, an unavailable source or unclear authorization.
- GitHub is canonical for versioned artifacts. Notion is the continuity and checkpoint layer; link to repository files and do not duplicate them. Synchronization policy is kept in the Notion Agent Operating Guide, not here.
