
# Implementation Plan: Simple Script Conversion with Validated API Endpoints

**Branch**: `004-cli-performance-response` | **Date**: 2025-10-25 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/004-cli-performance-response/spec.md`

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
Convert existing CLI-based SNUTT lecture reminder testing tool to a simple Python script that maintains all core functionality (dual lecture creation modes, reminder testing workflow) while eliminating CLI framework dependencies, test infrastructure, and performance monitoring. The script will use only validated API endpoints from current SNUTT API documentation and implement simplified error handling that displays API responses and exits immediately on errors.

## Technical Context
**Language/Version**: Python 3.11+ (as specified in CLAUDE.md)
**Primary Dependencies**: requests (HTTP client), python-dateutil (time handling), minimal dependencies only
**Storage**: Configuration file for API credentials, no persistent data storage required
**Testing**: N/A (requirement to eliminate all test infrastructure)
**Target Platform**: Desktop/server Python execution environment
**Project Type**: Single project (simple script architecture)
**Performance Goals**: N/A (requirement to remove performance monitoring)
**Constraints**: Simple script execution, immediate error termination, validated API endpoints only
**Scale/Scope**: Single script for lecture reminder testing workflow

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Since the constitution is in template form, applying general principles:

**Initial Check**:
- **Simplicity**: ✅ PASS - Script architecture is intentionally simplified
- **Minimal dependencies**: ✅ PASS - Only requests and python-dateutil
- **Clear purpose**: ✅ PASS - Focused on SNUTT API testing workflow
- **No over-engineering**: ✅ PASS - Eliminates CLI framework, tests, performance monitoring

**Post-Design Re-evaluation**:
- **Single responsibility**: ✅ PASS - Script has one clear purpose: test SNUTT reminder workflow
- **Minimal complexity**: ✅ PASS - Linear execution flow, no state management
- **Dependencies justified**: ✅ PASS - Each dependency serves specific purpose (HTTP, time handling)
- **No architectural violations**: ✅ PASS - Simple script approach aligns with requirements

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
├── models/           # Data models (to be simplified)
├── services/         # API interaction services (to be simplified)
├── cli/              # CLI components (to be eliminated)
└── lib/              # Utility libraries (to be simplified)

script.py             # New simple script (to be created)
config.json           # Simple configuration file
```

**Structure Decision**: Converting from existing single project structure to simplified script-based approach. The current `src/` directory structure will be consolidated into a single executable script with minimal configuration file for API credentials and parameters.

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
- Generate tasks based on simplified script requirements (NO TESTS per specification)
- Configuration validation task
- Script creation task with API integration
- Time calculation logic task
- Dual lecture mode implementation task
- Error handling and response display task

**Ordering Strategy**:
- Linear implementation order matching script execution flow:
  1. Configuration loading and validation
  2. Time calculation utilities
  3. API client implementation
  4. Lecture creation modes (custom and existing)
  5. Reminder setting functionality
  6. Error handling and script integration
- No parallel execution needed (single script file)

**Estimated Output**: 8-10 numbered, ordered tasks in tasks.md

**Key Differences from Standard Approach**:
- NO contract test tasks (tests eliminated per requirements)
- NO TDD workflow (tests eliminated per requirements)
- Focus on direct implementation tasks
- Single script file as target (not multiple modules)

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
- [x] Phase 0: Research complete (/plan command)
- [x] Phase 1: Design complete (/plan command)
- [x] Phase 2: Task planning complete (/plan command - describe approach only)
- [ ] Phase 3: Tasks generated (/tasks command)
- [ ] Phase 4: Implementation complete
- [ ] Phase 5: Validation passed

**Gate Status**:
- [x] Initial Constitution Check: PASS
- [x] Post-Design Constitution Check: PASS
- [x] All NEEDS CLARIFICATION resolved
- [x] Complexity deviations documented (N/A - no violations)

---
*Based on Constitution v2.1.1 - See `/memory/constitution.md`*
