# Tasks: Dual Lecture Creation Mode Enhancement

**Input**: Design documents from `/specs/002-2-post-tables/`
**Prerequisites**: plan.md, research.md, data-model.md, contracts/, quickstart.md

## Execution Flow (main)
```
1. Load plan.md from feature directory ✓
   → Extract: Python 3.11+, click CLI, requests, pydantic, pytest
2. Load design documents ✓:
   → data-model.md: 4 entities (LectureMode, ExistingLectureRequest, CustomLectureRequest, TimeModificationRequest)
   → contracts/: 3 API contracts (existing lecture, custom lecture, time modification)
   → research.md: CLI framework decisions, dual mode patterns
   → quickstart.md: 5 test scenarios for validation
3. Generate tasks by category ✓
4. Apply TDD ordering rules ✓
5. Mark parallel tasks [P] for independent files ✓
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Phase 3.1: Setup
- [x] T001 Create project structure per implementation plan (src/ and tests/ directories)
- [x] T002 Initialize Python project with requirements.txt (requests, click, pydantic, python-dateutil, pytest)
- [x] T003 [P] Configure linting and formatting tools (ruff configuration)

## Phase 3.2: Tests First (TDD) ⚠️ MUST COMPLETE BEFORE 3.3
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**
- [x] T004 [P] Contract test POST /tables/{timetableId}/lecture/{lectureId} in tests/contract/test_existing_lecture_api.py
- [x] T005 [P] Contract test POST /tables/{timetableId}/lecture in tests/contract/test_custom_lecture_api.py
- [x] T006 [P] Contract test PUT /tables/{timetableId}/lecture/{timetableLectureId} in tests/contract/test_time_modification_api.py
- [x] T007 [P] Integration test existing lecture workflow in tests/integration/test_existing_lecture_workflow.py
- [x] T008 [P] Integration test custom lecture workflow in tests/integration/test_custom_lecture_workflow.py
- [x] T009 [P] Integration test dual mode CLI interface in tests/integration/test_dual_mode_cli.py
- [x] T010 [P] End-to-end test complete lecture creation scenarios in tests/integration/test_end_to_end.py

## Phase 3.3: Core Implementation (ONLY after tests are failing)
### Models (Parallel - Different Files)
- [x] T011 [P] LectureMode model in src/models/lecture_mode.py
- [x] T012 [P] ExistingLectureRequest model in src/models/existing_lecture.py
- [x] T013 [P] CustomLectureRequest model in src/models/custom_lecture.py
- [x] T014 [P] TimeModificationRequest model in src/models/time_modification.py

### Core Services (Sequential Dependencies)
- [x] T015 API client base with authentication in src/services/api_client.py
- [x] T016 TimetableService for timetable operations in src/services/timetable_service.py
- [x] T017 LectureService for lecture operations in src/services/lecture_service.py

### CLI Interface (Sequential Dependencies)
- [x] T018 Main CLI application structure in src/cli/__init__.py
- [x] T019 Base CLI commands and common options in src/cli/commands.py
- [x] T020 Lecture-specific CLI commands (add-existing, add-custom) in src/cli/lecture_commands.py

## Phase 3.4: Integration & Utilities
- [x] T021 [P] Authentication utilities in src/lib/auth.py
- [x] T022 [P] Configuration management in src/lib/config.py
- [x] T023 [P] Time utilities and KST handling in src/lib/time_utils.py
- [x] T024 Input validation and error handling integration
- [x] T025 CLI error formatting and user feedback

## Phase 3.5: Polish
- [x] T026 [P] Unit tests for models in tests/unit/test_models.py
- [x] T027 [P] Unit tests for services in tests/unit/test_services.py
- [x] T028 [P] Unit tests for CLI commands in tests/unit/test_cli_commands.py
- [x] T029 Performance validation (API response < 2s, CLI startup < 1s)
- [x] T030 Quickstart scenario validation from quickstart.md
- [x] T031 Code cleanup and remove duplication
- [x] T032 Final integration testing and manual validation

## Dependencies
```
Setup (T001-T003) → Tests (T004-T010) → Models (T011-T014) → Services (T015-T017) → CLI (T018-T020) → Integration (T021-T025) → Polish (T026-T032)

Critical Dependencies:
- T015 (API client) blocks T016, T017 (services)
- T016, T017 (services) block T020 (CLI commands)
- T018, T019 (CLI base) blocks T020 (lecture commands)
- All models (T011-T014) can run in parallel
- All contract tests (T004-T006) can run in parallel
- All integration tests (T007-T010) can run in parallel
```

## Parallel Execution Examples

### Phase 3.2: Launch All Tests Together
```bash
# Contract tests - can run in parallel
Task: "Contract test POST /tables/{timetableId}/lecture/{lectureId} in tests/contract/test_existing_lecture_api.py"
Task: "Contract test POST /tables/{timetableId}/lecture in tests/contract/test_custom_lecture_api.py"
Task: "Contract test PUT /tables/{timetableId}/lecture/{timetableLectureId} in tests/contract/test_time_modification_api.py"

# Integration tests - can run in parallel
Task: "Integration test existing lecture workflow in tests/integration/test_existing_lecture_workflow.py"
Task: "Integration test custom lecture workflow in tests/integration/test_custom_lecture_workflow.py"
Task: "Integration test dual mode CLI interface in tests/integration/test_dual_mode_cli.py"
Task: "End-to-end test complete lecture creation scenarios in tests/integration/test_end_to_end.py"
```

### Phase 3.3: Launch All Models Together
```bash
# Model creation - can run in parallel (different files)
Task: "LectureMode model in src/models/lecture_mode.py"
Task: "ExistingLectureRequest model in src/models/existing_lecture.py"
Task: "CustomLectureRequest model in src/models/custom_lecture.py"
Task: "TimeModificationRequest model in src/models/time_modification.py"
```

### Phase 3.4: Launch Utilities Together
```bash
# Utility libraries - can run in parallel (different files)
Task: "Authentication utilities in src/lib/auth.py"
Task: "Configuration management in src/lib/config.py"
Task: "Time utilities and KST handling in src/lib/time_utils.py"
```

## File Structure Reference
```
src/
├── models/
│   ├── lecture_mode.py         # T011
│   ├── existing_lecture.py     # T012
│   ├── custom_lecture.py       # T013
│   └── time_modification.py    # T014
├── services/
│   ├── api_client.py           # T015
│   ├── timetable_service.py    # T016
│   └── lecture_service.py      # T017
├── cli/
│   ├── __init__.py             # T018
│   ├── commands.py             # T019
│   └── lecture_commands.py     # T020
└── lib/
    ├── auth.py                 # T021
    ├── config.py               # T022
    └── time_utils.py           # T023

tests/
├── contract/
│   ├── test_existing_lecture_api.py    # T004
│   ├── test_custom_lecture_api.py      # T005
│   └── test_time_modification_api.py   # T006
├── integration/
│   ├── test_existing_lecture_workflow.py  # T007
│   ├── test_custom_lecture_workflow.py    # T008
│   ├── test_dual_mode_cli.py              # T009
│   └── test_end_to_end.py                 # T010
└── unit/
    ├── test_models.py          # T026
    ├── test_services.py        # T027
    └── test_cli_commands.py    # T028
```

## Key Implementation Notes
1. **CLI Commands**: Implement `add-existing` and `add-custom` subcommands using Click framework
2. **API Integration**: Use requests library with bearer token authentication (x-access-apikey, x-access-token)
3. **Time Handling**: KST timezone, day-of-week (0-6) and minutes-from-midnight (0-1435) format
4. **Validation**: Pydantic models for request/response validation with clear error messages
5. **Error Handling**: API errors bubble up with user-friendly CLI messages, no custom conflict resolution

## Validation Checklist
- [x] All contracts have corresponding tests (T004-T006)
- [x] All entities have model tasks (T011-T014)
- [x] All tests come before implementation (Phase 3.2 before 3.3)
- [x] Parallel tasks truly independent (different files)
- [x] Each task specifies exact file path
- [x] No task modifies same file as another [P] task
- [x] TDD ordering enforced (tests must fail before implementation)
- [x] All quickstart scenarios covered in integration tests