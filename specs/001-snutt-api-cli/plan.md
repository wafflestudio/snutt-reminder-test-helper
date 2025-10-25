
# Implementation Plan: SNUTT Lecture Reminder Testing CLI

**Branch**: `001-snutt-api-cli` | **Date**: 2025-09-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/Users/song-dongyeob/PycharmProjects/SnuttReminderTest/specs/001-snutt-api-cli/spec.md`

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
CLI tool to test SNUTT's lecture reminder functionality by automatically creating lectures in timetables and setting up reminders. The tool accepts user input for API configuration, timing parameters, and lecture details, then performs automated workflow of timetable management and reminder scheduling using Python with HTTP client libraries for SNUTT API integration.

## Technical Context
**Language/Version**: Python 3.11+
**Primary Dependencies**: requests (HTTP client), click (CLI framework), pydantic (data validation), python-dateutil (time handling)
**Storage**: Configuration file (JSON/YAML) for API credentials, no persistent data storage required
**Testing**: pytest for unit and integration testing, responses library for HTTP mocking
**Target Platform**: Cross-platform CLI (Linux, macOS, Windows)
**Project Type**: single - standalone CLI application
**Performance Goals**: <2 seconds for complete workflow execution, <500ms for individual API calls
**Constraints**: Must handle KST timezone, 11:55 PM end time limit, FCM push notification setup
**Scale/Scope**: Single-user testing tool, ~500 LOC estimated, 6-8 CLI commands

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Code Quality Gates**:
- [x] Type annotations included where applicable (Python typing)
- [x] Linting rules compliance (flake8, black, mypy)
- [x] Code complexity justified for any non-standard approaches

**Testing Standards Gates**:
- [x] TDD approach planned (tests before implementation)
- [x] Test coverage targets defined (90% core logic, 100% critical paths)
- [x] Integration tests planned for external dependencies (SNUTT API)

**Performance Requirements Gates**:
- [x] Response time targets defined (<2s workflow, <500ms API calls)
- [x] Database optimization plan not applicable (no database)
- [x] Performance testing approach documented

**Security & UX Gates**:
- [x] Security review requirements identified (credential storage, API authentication)
- [x] User experience consistency verified (CLI interface standards)
- [x] Accessibility requirements addressed (CLI accessibility practices)

## Project Structure

### Documentation (this feature)
```
specs/001-snutt-api-cli/
├── plan.md              # This file (/plan command output)
├── research.md          # Phase 0 output (/plan command)
├── data-model.md        # Phase 1 output (/plan command)
├── quickstart.md        # Phase 1 output (/plan command)
├── contracts/           # Phase 1 output (/plan command)
└── tasks.md             # Phase 2 output (/tasks command - NOT created by /plan)
```

### Source Code (repository root)
```
snutt_reminder_cli/
├── __init__.py
├── cli/
│   ├── __init__.py
│   ├── commands.py      # Click CLI commands
│   └── main.py          # CLI entry point
├── models/
│   ├── __init__.py
│   ├── timetable.py     # Timetable data model
│   ├── lecture.py       # Lecture data model
│   └── reminder.py      # Reminder data model
├── services/
│   ├── __init__.py
│   ├── snutt_api.py     # SNUTT API client
│   ├── time_handler.py  # Time calculation logic
│   └── config.py        # Configuration management
└── utils/
    ├── __init__.py
    ├── validators.py    # Input validation
    └── logger.py        # Logging utilities

tests/
├── __init__.py
├── contract/
│   ├── __init__.py
│   └── test_snutt_api_contracts.py
├── integration/
│   ├── __init__.py
│   ├── test_workflow.py
│   └── test_cli_commands.py
└── unit/
    ├── __init__.py
    ├── test_models.py
    ├── test_services.py
    └── test_utils.py

pyproject.toml           # Project configuration
requirements.txt         # Dependencies
README.md               # Project documentation
config.yaml.example     # Example configuration file
```

**Structure Decision**: Single Python package structure selected for CLI application. The structure follows Python best practices with clear separation of concerns: CLI interface, business models, service layer, and utilities. Test structure mirrors source with contract, integration, and unit test divisions.

## Phase 0: Outline & Research ✅
1. **Extracted unknowns from Technical Context**: No NEEDS CLARIFICATION items remain (resolved in clarification phase)
2. **Researched technology choices**:
   - CLI framework: Click for type safety and usability
   - HTTP client: requests for simplicity and reliability
   - Configuration: YAML + pydantic for validation
   - Time handling: python-dateutil + pytz for KST support
   - Testing: pytest + responses for comprehensive testing
3. **Consolidated findings** in `research.md` with decisions, rationales, and alternatives

**Output**: research.md complete with all technical decisions documented

## Phase 1: Design & Contracts ✅
*Prerequisites: research.md complete*

1. **Extracted entities from feature spec** → `data-model.md`:
   - Timetable, Lecture, Reminder, User, Configuration entities
   - Validation rules for time constraints and data integrity
   - State transitions for lecture and reminder lifecycle

2. **Generated API contracts** from functional requirements:
   - Timetable API: GET /timetables, POST /timetables, POST /timetables/{id}/lectures
   - Reminder API: POST /reminders, GET /reminders/{id}, DELETE /reminders/{id}
   - OpenAPI 3.0 schemas in `/contracts/` directory
   - Authentication headers (x-access-apikey, x-access-token) specified

3. **Generated contract tests** will be created in Phase 2 (tasks generation):
   - Contract tests for each endpoint defined
   - Request/response schema validation
   - Authentication and error handling tests

4. **Extracted test scenarios** from user stories → `quickstart.md`:
   - Happy path workflow validation
   - Edge cases: no timetable, late evening, auth failures
   - Performance benchmarks and success criteria

5. **Updated agent file**: Executed `update-agent-context.sh claude`
   - Added Python 3.11+, Click, requests, pydantic dependencies
   - Updated project structure information
   - Created CLAUDE.md with current tech stack

**Output**: data-model.md ✅, contracts/*.yaml ✅, quickstart.md ✅, CLAUDE.md ✅

## Phase 2: Task Planning Approach
*This section describes what the /tasks command will do - DO NOT execute during /plan*

**Task Generation Strategy**:
- Load `.specify/templates/tasks-template.md` as base
- Generate tasks from Phase 1 design artifacts:
  - data-model.md → 5 model creation tasks (Timetable, Lecture, Reminder, User, Config) [P]
  - contracts/timetable-api.yaml → 3 contract test tasks [P]
  - contracts/reminder-api.yaml → 3 contract test tasks [P]
  - quickstart.md scenarios → 5 integration test tasks
  - Service layer implementation → 4 service tasks (API client, time handler, config, validators)
  - CLI implementation → 3 CLI command tasks
  - Infrastructure → 3 setup tasks (project structure, dependencies, documentation)

**Ordering Strategy**:
- **Phase 3.1 Setup**: Project structure, dependencies, configuration
- **Phase 3.2 Tests First (TDD)**: All contract tests and integration tests [P]
- **Phase 3.3 Core Implementation**: Models [P], then services, then CLI commands
- **Phase 3.4 Integration**: End-to-end workflow, error handling, logging
- **Phase 3.5 Polish**: Unit tests [P], documentation, performance validation

**Dependency Management**:
- Models can be built in parallel (no dependencies)
- Services depend on models being complete
- CLI commands depend on services being complete
- All tests must be written before any implementation
- Integration tests can run in parallel once implementation is complete

**Estimated Output**: 26 numbered, ordered tasks in tasks.md
- Setup: 3 tasks
- Tests: 11 tasks (6 contract + 5 integration)
- Implementation: 9 tasks (5 models + 4 services)
- CLI: 3 tasks

**Parallelization Strategy**:
- Mark [P] for tasks that can run in parallel (different files, no dependencies)
- Contract tests for different APIs can run in parallel
- Model creation tasks can run in parallel
- Unit tests for different modules can run in parallel

**Success Criteria for /tasks Command**:
- All entities from data-model.md have corresponding model tasks
- All contracts have corresponding test tasks
- All quickstart scenarios have corresponding integration test tasks
- TDD order is enforced (tests before implementation)
- Dependencies are properly ordered
- Parallel tasks are clearly marked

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
- [x] Phase 0: Research complete (/plan command) ✅
- [x] Phase 1: Design complete (/plan command) ✅
- [x] Phase 2: Task planning complete (/plan command - describe approach only) ✅
- [ ] Phase 3: Tasks generated (/tasks command)
- [ ] Phase 4: Implementation complete
- [ ] Phase 5: Validation passed

**Gate Status**:
- [x] Initial Constitution Check: PASS ✅
- [x] Post-Design Constitution Check: PASS ✅
- [x] All NEEDS CLARIFICATION resolved ✅
- [x] Complexity deviations documented (none required) ✅

**Artifacts Generated**:
- [x] research.md - Technical decisions and rationale ✅
- [x] data-model.md - Entity definitions and validation rules ✅
- [x] contracts/timetable-api.yaml - Timetable API specification ✅
- [x] contracts/reminder-api.yaml - Reminder API specification ✅
- [x] quickstart.md - User scenarios and validation tests ✅
- [x] CLAUDE.md - Agent context with tech stack ✅
- [x] plan.md - This implementation plan ✅

---
*Based on Constitution v1.0.0 - See `/memory/constitution.md`*
