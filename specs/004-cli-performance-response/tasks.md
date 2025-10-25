# Tasks: Simple Script Conversion with Validated API Endpoints

**Input**: Design documents from `/specs/004-cli-performance-response/`
**Prerequisites**: plan.md (required), research.md, data-model.md, contracts/

## Execution Flow (main)
```
1. Load plan.md from feature directory
   → Extract: Python 3.11+, requests, python-dateutil, single script architecture
2. Load design documents:
   → data-model.md: ScriptConfiguration, LectureTime, APIResponse
   → contracts/: SNUTT API endpoints (timetable, lecture, reminder)
   → research.md: Configuration decisions, error handling approach
3. Generate tasks by category:
   → Setup: script structure, dependencies, configuration
   → Core: time calculations, API client, dual lecture modes
   → Integration: script assembly, error handling
   → NO TESTS: Testing infrastructure eliminated per specification
4. Apply task rules:
   → All tasks sequential (single script file)
   → Linear execution flow matching script operation
5. Number tasks sequentially (T001, T002...)
6. Create execution dependencies
7. Validate task completeness for simplified script
```

## Format: `[ID] Description`
- No parallel execution (single script file)
- Include exact file paths in descriptions

## Path Conventions
- Single script: `script.py` at repository root
- Configuration: `config.json` at repository root
- NO test directories per specification requirements

## Phase 3.1: Setup
- [x] T001 Create script.py file structure with main execution flow
- [x] T002 Create config.json template with all required fields from ScriptConfiguration
- [x] T003 Implement configuration loading and validation in script.py

## Phase 3.2: Core Utilities (NO TESTS per specification)
- [x] T004 Implement time calculation functions in script.py (notification time to lecture time conversion)
- [x] T005 Implement KST timezone handling and day-of-week conversion in script.py
- [x] T006 Implement SNUTT time format conversion (minutes from midnight) in script.py

## Phase 3.3: API Client Implementation
- [x] T007 Implement authentication headers setup in script.py
- [x] T008 Implement GET /tables/{semester} timetable retrieval in script.py
- [x] T009 Implement POST /tables/{timetableId}/lecture custom lecture creation in script.py
- [x] T010 Implement POST /tables/{timetableId}/lecture/{lectureId} existing lecture addition in script.py
- [x] T011 Implement PUT /tables/{timetableId}/lecture/{timetableLectureId} time modification in script.py
- [x] T012 Implement PUT /tables/{timetableId}/lecture/{timetableLectureId}/reminder reminder setting in script.py

## Phase 3.4: Dual Lecture Mode Logic
- [x] T013 Implement custom lecture mode workflow in script.py (configuration → API call)
- [x] T014 Implement existing lecture mode workflow in script.py (add → modify time)
- [x] T015 Implement lecture mode selection logic based on configuration in script.py

## Phase 3.5: Error Handling and Integration
- [x] T016 Implement immediate error termination with full API response display in script.py
- [x] T017 Implement script execution flow integration (config → calculate → create → remind) in script.py
- [x] T018 Implement success/failure feedback and appropriate exit codes in script.py

## Phase 3.6: Final Script Assembly
- [x] T019 Integrate all components into single executable script with proper execution order
- [x] T020 Add script progress messages and status output
- [x] T021 Validate script against quickstart scenarios (manual validation only, no automated tests)

## Dependencies
- T001-T003 (setup) before T004-T006 (utilities)
- T004-T006 (utilities) before T007-T012 (API client)
- T007-T012 (API client) before T013-T015 (lecture modes)
- T013-T015 (lecture modes) before T016-T018 (error handling)
- T016-T018 (error handling) before T019-T021 (final assembly)

## Implementation Notes
- **NO TESTS**: All test tasks eliminated per specification requirement
- **Single File**: All implementation in script.py (no module separation)
- **Immediate Termination**: Script exits on any error with full response display
- **Linear Flow**: No complex state management or recovery mechanisms
- **Minimal Dependencies**: Only requests and python-dateutil allowed

## Task Files
- `script.py` - Main executable script (all functionality)
- `config.json` - Configuration template

## Validation Approach (Manual Only)
Based on quickstart.md scenarios:
1. Test custom lecture creation mode
2. Test existing lecture addition mode
3. Test API error handling (display response and exit)
4. Test configuration validation
5. Verify time calculations work correctly

## Success Criteria
- Single script.py file that executes the complete SNUTT reminder workflow
- Configuration-driven operation with simple JSON file
- Proper error handling with immediate termination
- All core functionality from previous CLI versions preserved
- Script runs without external test dependencies