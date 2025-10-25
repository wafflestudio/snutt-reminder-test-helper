
# Implementation Plan: Dual Lecture Creation Mode Enhancement

**Branch**: `002-2-post-tables` | **Date**: 2025-10-25 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-2-post-tables/spec.md`

## Execution Flow (/plan command scope)
```
1. Load feature spec from Input path
   → If not found: ERROR "No feature spec at {path}"
2. Fill Technical Context (scan for NEEDS CLARIFICATION)
   → Detect Project Type from file system structure or context (web=frontend+backend, mobile=app+api)
   → Set Structure Decision based on project type
3. Fill the Constitution Check section based on the content of the constitution document.
4. Evaluate Constitution Check section below
   → If violations exist: Document in Complexity Tracking
   → If no justification possible: ERROR "Simplify approach first"
   → Update Progress Tracking: Initial Constitution Check
5. Execute Phase 0 → research.md
   → If NEEDS CLARIFICATION remain: ERROR "Resolve unknowns"
6. Execute Phase 1 → contracts, data-model.md, quickstart.md, agent-specific template file (e.g., `CLAUDE.md` for Claude Code, `.github/copilot-instructions.md` for GitHub Copilot, `GEMINI.md` for Gemini CLI, `QWEN.md` for Qwen Code or `AGENTS.md` for opencode).
7. Re-evaluate Constitution Check section
   → If new violations: Refactor design, return to Phase 1
   → Update Progress Tracking: Post-Design Constitution Check
8. Plan Phase 2 → Describe task generation approach (DO NOT create tasks.md)
9. STOP - Ready for /tasks command
```

**IMPORTANT**: The /plan command STOPS at step 7. Phases 2-4 are executed by other commands:
- Phase 2: /tasks command creates tasks.md
- Phase 3-4: Implementation execution (manual or via tools)

## Summary
Enhance the SNUTT API CLI to support dual lecture creation modes: adding existing lectures from the course catalog (with lecture ID) and creating custom lectures from scratch. When adding existing lectures, users can modify the timing after creation. Implementation using Python CLI with simple print-based I/O for user interaction.

## Technical Context
**Language/Version**: Python 3.11+
**Primary Dependencies**: requests (HTTP client), click (CLI framework), pydantic (data validation), python-dateutil (time handling)
**Storage**: Configuration file for API credentials, no persistent data storage required
**Testing**: pytest for unit and integration testing
**Target Platform**: Cross-platform CLI (Linux, macOS, Windows)
**Project Type**: single - CLI application
**Performance Goals**: Sub-second API response handling, efficient CLI interaction
**Constraints**: Simple print-based I/O, no GUI components, bearer token authentication required
**Scale/Scope**: Single-user CLI tool, supports dual lecture creation modes, API integration testing focus

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Code Quality Gate**: ✅ PASS - Feature enhances existing CLI with dual mode support, follows modular design
**Testing Standards Gate**: ✅ PASS - TDD approach planned with contract tests and integration tests
**UX Consistency Gate**: ✅ PASS - Maintains consistent CLI interface, simple print-based I/O as specified
**Performance Requirements Gate**: ✅ PASS - Sub-second API response targets, efficient CLI interaction design
**Security & Data Protection Gate**: ✅ PASS - Uses existing bearer token authentication, no additional sensitive data handling

## Project Structure

### Documentation (this feature)
```
specs/[###-feature]/
├── plan.md              # This file (/plan command output)
├── research.md          # Phase 0 output (/plan command)
├── data-model.md        # Phase 1 output (/plan command)
├── quickstart.md        # Phase 1 output (/plan command)
├── contracts/           # Phase 1 output (/plan command)
└── tasks.md             # Phase 2 output (/tasks command - NOT created by /plan)
```

### Source Code (repository root)
```
src/
├── models/
│   ├── lecture_mode.py
│   ├── existing_lecture.py
│   ├── custom_lecture.py
│   └── time_modification.py
├── services/
│   ├── api_client.py
│   ├── lecture_service.py
│   └── timetable_service.py
├── cli/
│   ├── __init__.py
│   ├── commands.py
│   └── lecture_commands.py
└── lib/
    ├── auth.py
    ├── config.py
    └── time_utils.py

tests/
├── contract/
│   ├── test_existing_lecture_api.py
│   ├── test_custom_lecture_api.py
│   └── test_time_modification_api.py
├── integration/
│   ├── test_dual_mode_workflow.py
│   └── test_end_to_end.py
└── unit/
    ├── test_models.py
    ├── test_services.py
    └── test_cli_commands.py
```

**Structure Decision**: Single project structure selected for CLI application. Organized into models (data structures), services (API integration), CLI (command interface), and lib (utilities). Tests structured by type: contract (API validation), integration (workflow testing), and unit (component testing).

## Phase 0: Outline & Research
1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:
   ```
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

## Phase 1: Design & Contracts
*Prerequisites: research.md complete*

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Generate contract tests** from contracts:
   - One test file per endpoint
   - Assert request/response schemas
   - Tests must fail (no implementation yet)

4. **Extract test scenarios** from user stories:
   - Each story → integration test scenario
   - Quickstart test = story validation steps

5. **Update agent file incrementally** (O(1) operation):
   - Run `.specify/scripts/bash/update-agent-context.sh claude`
     **IMPORTANT**: Execute it exactly as specified above. Do not add or remove any arguments.
   - If exists: Add only NEW tech from current plan
   - Preserve manual additions between markers
   - Update recent changes (keep last 3)
   - Keep under 150 lines for token efficiency
   - Output to repository root

**Output**: data-model.md, /contracts/*, failing tests, quickstart.md, agent-specific file

## Phase 2: Task Planning Approach
*This section describes what the /tasks command will do - DO NOT execute during /plan*

**Task Generation Strategy**:
- Load `.specify/templates/tasks-template.md` as base
- Generate tasks from Phase 1 design docs (contracts, data model, quickstart)
- Contract tests: 3 test files for existing lecture, custom lecture, and time modification APIs [P]
- Model creation: 4 model files for lecture mode, existing lecture, custom lecture, and time modification [P]
- Service implementation: API client, lecture service, timetable service
- CLI commands: Main CLI structure and lecture-specific commands
- Integration tests: Dual mode workflow and end-to-end testing
- Configuration and utilities: Auth, config management, time utilities

**Ordering Strategy**:
- Phase 1: Contract tests (can run in parallel, should fail initially)
- Phase 2: Data models (foundational, can run in parallel)
- Phase 3: Core services (API client first, then domain services)
- Phase 4: CLI interface (commands depend on services)
- Phase 5: Integration tests and utilities
- Phase 6: Configuration and setup

**Estimated Output**: 18-22 numbered, ordered tasks in tasks.md

**IMPORTANT**: This phase is executed by the /tasks command, NOT by /plan

## Phase 3+: Future Implementation
*These phases are beyond the scope of the /plan command*

**Phase 3**: Task execution (/tasks command creates tasks.md)  
**Phase 4**: Implementation (execute tasks.md following constitutional principles)  
**Phase 5**: Validation (run tests, execute quickstart.md, performance validation)

## Complexity Tracking
*Fill ONLY if Constitution Check has violations that must be justified*

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |


## Progress Tracking
*This checklist is updated during execution flow*

**Phase Status**:
- [✓] Phase 0: Research complete (/plan command)
- [✓] Phase 1: Design complete (/plan command)
- [✓] Phase 2: Task planning complete (/plan command - describe approach only)
- [ ] Phase 3: Tasks generated (/tasks command)
- [ ] Phase 4: Implementation complete
- [ ] Phase 5: Validation passed

**Gate Status**:
- [✓] Initial Constitution Check: PASS
- [✓] Post-Design Constitution Check: PASS
- [✓] All NEEDS CLARIFICATION resolved
- [✓] Complexity deviations documented (none required)

---
*Based on Constitution v2.1.1 - See `/memory/constitution.md`*
