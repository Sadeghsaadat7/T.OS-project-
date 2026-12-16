# TOS — External AI Memory / Trading Operations System

**Document ID:** TOS-REPO-README  
**Version:** 1.1  
**Lifecycle status:** CURRENT — REPOSITORY ENTRY POINT  
**Updated:** 2026-12-16


## Purpose
Portable external memory for the TOS (Trading Operations System) project, designed to let different AI systems reconstruct the project's context, architecture, prompt standards, research methodology and roadmap without relying on one chat history.

## Mandatory document preservation

Every coherent document version produced in TOS must be saved in full immediately to an authorized durable repository. No note, draft, review copy, rejected version or accepted artifact may remain only in chat, Writing Blocks, model memory or a temporary workspace. Each artifact requires a stable ID, title, version, status, project/workstream, date and direct location; verify the exact saved content and link it from Registry and Checkpoint before handoff or dependent work. When GitHub publication is not authorized, preserve the full text in Notion Agent Documents. This rule is binding even if DPCS-001 is inaccessible. Detailed procedure: [DPCS-001 v1.1](https://app.notion.com/p/4381bbfad5e881dcacd2fe5e437a16bc).

## Repository map
- `AI_GUIDE .md` — mandatory entry point and operating guide for AI systems
- `TOS_External_Memory/` — structured external project memory
- `01_PROJECT_OVERVIEW.md` — project identity, objective and philosophy
- `02_TOS_ARCHITECTURE.md` — layers and separation of responsibilities
- `03_ANALYSIS_LAYER.md` — analysis architecture, Time/Price separation
- `04_ICT_KNOWLEDGE_ACQUISITION.md` — ICT research system and source discipline
- `05_PROMPT_ENGINEERING_STANDARD.md` — seven-page prompt-engineering standard
- `06_MASTER_PROMPT_TEMPLATE.md` — canonical prompt template
- `07_AGENT_SPECIFICATION.md` — agent specification standard
- `08_OUTPUT_AND_HANDOFF_SCHEMA.md` — output/evidence/handoff protocol
- `09_RESEARCH_WORKFLOW.md` — ICT-to-TOS research workflow
- `10_RULES_AND_DECISIONS.md` — non-negotiable rules and decisions
- `11_ROADMAP.md` — project roadmap
- `12_AI_BOOTSTRAP_CONTEXT.md` — compact context for a new AI
- `MANIFEST.yaml` — machine-readable project metadata
- `CHANGELOG.md` — version history

## Current direction
The project has moved from personal ICT study to system engineering. The immediate objective is to build an ICT Knowledge Acquisition System: multiple research agents first reconstruct Michael Huddleston's teaching from primary sources, then audit and organize it, and only after that derive the final TOS agent inventory.

## Core architecture
1. Analysis
2. Risk Measurement
3. Timing / Scheduling
4. Monitoring

Within Analysis, preserve Context/Content, Time Alignment, Price Alignment, Multi-timeframe/Macro Review, and Models/Setups as distinct analytical responsibilities until validated research establishes a better architecture.

## ICT source hierarchy
1. Direct original teaching by Michael Huddleston / ICT
2. Official ICT publications/channels
3. Archived copies of original ICT teaching
4. Third-party transcripts/archives for discovery or verification
5. Third-party explanations only as secondary references

Third-party interpretations must never be presented as ICT doctrine.

## Research status
`PRIMARY-VERIFIED`, `SECONDARY-VERIFIED`, `UNVERIFIED`, `INTERPRETATION`, `CONFLICT`, `UNKNOWN`.

## Human role
The user remains the engineer, project owner, architect and final monitor. Agents are specialized components with bounded responsibilities.


## Current Project State — 2026-12-02

- **Current continuity report:** [TOS Project Status & Workflow Continuity Report v1.5](TOS_External_Memory/TOS_Project_Status_and_Workflow_Continuity_Report_v1.5_FINAL.md).
- **Current hold plan:** see the existing [TOS Current Checkpoint](https://app.notion.com/p/4291bbfad5e8816ca0bec19060e40406).
- **Status:** HOLD before the next stage while required prior document and evidence items are closed or classified. CP-02 remains BLOCKED; no E1 implementation or execution is established by the design documents.
