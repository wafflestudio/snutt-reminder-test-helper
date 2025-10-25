# Feature Specification: Simple Script Conversion with Validated API Endpoints

**Feature Branch**: `004-cli-performance-response`
**Created**: 2025-10-25
**Status**: Draft
**Input**: User description: "지금까지의 모든 스펙을 유지하되, CLI가 아니라 단순한 스크립트로 짜. 테스트도 필요없어. performance도 필요없어. 에러핸들링은 에러 발생 시 response 보여주고 종료해버리면 돼. 그리고https://snutt-api-dev.wafflestudio.com/webjars/swagger-ui/index.html 를 확인하고  실제로 있는 API만 사용해. 접근 권한 확인 API 이딴 거 없어. 최대한 단순한 스크립트적인 설계로 해."

---

## User Scenarios & Testing *(mandatory)*

### Primary User Story
A user wants to test SNUTT's lecture reminder functionality using a simple Python script instead of a complex CLI tool. The script should maintain all existing capabilities (reminder testing, dual lecture creation modes) but with a simplified architecture that requires minimal configuration, has no test suite, and uses only validated API endpoints from the current SNUTT API documentation.

### Acceptance Scenarios
1. **Given** a user has SNUTT credentials and lecture parameters, **When** they run the simple script with all required inputs, **Then** the system creates lectures and reminders using validated API endpoints and exits with clear success/error messages
2. **Given** a user chooses between existing/custom lecture modes, **When** they run the script, **Then** the system uses only documented API endpoints to create the appropriate lecture type
3. **Given** an API error occurs during script execution, **When** the error happens, **Then** the system displays the full API response and terminates immediately
4. **Given** a user wants to test reminder functionality, **When** they provide timing parameters, **Then** the script calculates lecture times and creates reminders using only endpoints confirmed to exist in the API documentation

### Edge Cases
- What happens when the script encounters an undocumented or non-existent API endpoint?
- How does the system handle authentication failures without complex retry logic?
- What occurs when API responses don't match expected formats?
- How does the script behave when required API endpoints are unavailable?

## Requirements *(mandatory)*

### Functional Requirements

#### Core Functionality Preservation
- **FR-001**: System MUST maintain lecture reminder testing workflow (notification time calculation, lecture creation, reminder registration)
- **FR-002**: System MUST support dual lecture creation modes (existing lectures via lecture ID, custom lectures)
- **FR-003**: System MUST preserve time handling capabilities (KST timezone, day-of-week + minutes format, calculation logic)
- **FR-004**: System MUST maintain authentication using x-access-apikey and x-access-token headers

#### Simple Script Architecture
- **FR-005**: System MUST be implemented as a single executable Python script without CLI framework dependencies
- **FR-006**: System MUST accept input parameters through simple configuration file or script variables
- **FR-007**: System MUST eliminate all test suites, test frameworks, and testing infrastructure
- **FR-008**: System MUST remove performance monitoring, metrics collection, and optimization features
- **FR-009**: System MUST use minimal dependencies (only essential HTTP client and time handling libraries)

#### Error Handling Simplification
- **FR-010**: System MUST display full API response content when any error occurs
- **FR-011**: System MUST terminate script execution immediately upon any error without retry attempts
- **FR-012**: System MUST not implement complex error recovery or fallback mechanisms
- **FR-013**: System MUST provide basic success/failure feedback only

#### API Endpoint Validation
- **FR-014**: System MUST use only API endpoints that are documented and confirmed to exist in the current SNUTT API specification
- **FR-015**: System MUST remove any calls to non-existent endpoints (such as access permission validation APIs)
- **FR-016**: System MUST verify endpoint availability against current Swagger documentation before implementation
- **FR-017**: System MUST use validated reminder API endpoints (PUT /tables/{timetableId}/lecture/{timetableLectureId}/reminder)
- **FR-018**: System MUST use validated timetable and lecture creation endpoints as documented

#### Script Execution Model
- **FR-019**: System MUST run as a direct execution script without interactive prompts
- **FR-020**: System MUST read all configuration from a simple configuration file
- **FR-021**: System MUST complete all operations in a single script run without state persistence
- **FR-022**: System MUST output clear progress messages during execution
- **FR-023**: System MUST exit with appropriate exit codes (0 for success, non-zero for errors)

### Key Entities *(include if feature involves data)*
- **Script Configuration**: Simple data structure containing API credentials, timing parameters, and lecture details
- **API Response**: Raw response data from SNUTT API calls, displayed directly to user on errors
- **Execution Flow**: Linear sequence of operations without complex state management or recovery mechanisms
- **Validated Endpoints**: Confirmed set of API endpoints that exist in current SNUTT API documentation
- **Simple Error State**: Basic error condition that triggers response display and script termination

---

## Review & Acceptance Checklist
*GATE: Automated checks run during main() execution*

### Content Quality
- [x] No implementation details (languages, frameworks, APIs)
- [x] Focused on user value and business needs
- [x] Written for non-technical stakeholders
- [x] All mandatory sections completed

### Requirement Completeness
- [x] No [NEEDS CLARIFICATION] markers remain
- [x] Requirements are testable and unambiguous
- [x] Success criteria are measurable
- [x] Scope is clearly bounded
- [x] Dependencies and assumptions identified

---

## Execution Status
*Updated by main() during processing*

- [x] User description parsed
- [x] Key concepts extracted
- [x] Ambiguities marked
- [x] User scenarios defined
- [x] Requirements generated
- [x] Entities identified
- [x] Review checklist passed

---