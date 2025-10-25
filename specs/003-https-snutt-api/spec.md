# Feature Specification: SNUTT API Endpoint Alignment and Enhanced CLI

**Feature Branch**: `003-https-snutt-api`
**Created**: 2025-09-27
**Status**: Draft
**Input**: User description: "지금까지의 스펙을 유지하되, 현재 https://snutt-api-dev.wafflestudio.com/webjars/swagger-ui/index.html를 보면 API 엔드포인트와 입출력이 달라져있으니 반영해줘"

## Clarifications

### Session 2025-09-27
- Q: What is the current authentication method for the SNUTT API? → A: Same headers (x-access-apikey and x-access-token)
- Q: What are the current API endpoints for timetable operations? → A: timetable API는 변하지 않았음
- Q: What changes occurred to lecture API endpoints or schemas? → A: lecture API도 바뀌지 않았음
- Q: What changes occurred to reminder API endpoints or functionality? → A: DELETE API 제거하고, PUT /tables/{timetableId}/lecture/{timetableLectureId}/reminder만을 사용. 해당 PUT API의 request, response body가 변경됨. GET /timetable/{timetableId}/lecture/reminders의 response body가 변경됨
- Q: Are there any new API features that should be leveraged for enhanced functionality? → A: No new features to leverage

---

## User Scenarios & Testing *(mandatory)*

### Primary User Story
A user wants to test SNUTT's lecture reminder functionality using a CLI tool that works with the current API endpoints. The tool should maintain all existing capabilities (reminder testing, dual lecture creation modes, time management) while adapting to the updated API structure and endpoints. Users should experience no functional degradation despite API changes.

### Acceptance Scenarios
1. **Given** the SNUTT API has updated endpoints, **When** the user runs the CLI with existing parameters, **Then** the system successfully creates lectures and reminders using the new API structure
2. **Given** a user wants to test reminder functionality, **When** they provide timing and lecture details, **Then** the system creates lectures via current API endpoints and registers reminders appropriately
3. **Given** a user chooses between existing/custom lecture modes, **When** they make their selection, **Then** the system uses the correct current API endpoints for each mode
4. **Given** the API structure has changed, **When** the user performs any operation, **Then** authentication and data formatting align with current API requirements
5. **Given** existing CLI functionality is preserved, **When** users perform previously supported operations, **Then** all features work seamlessly with updated endpoints

### Edge Cases
- What happens when the current API endpoints return different error codes than previously expected?
- How does the system handle changes in authentication requirements or header formats?
- What occurs when API response schemas have changed and data mapping is required?
- How does the system respond when new required parameters are introduced in API endpoints?
- What happens when previously available endpoints are deprecated or removed?

## Requirements *(mandatory)*

### Functional Requirements

#### Core Functionality Preservation
- **FR-001**: System MUST maintain all existing CLI functionality from previous specifications
- **FR-002**: System MUST support lecture reminder testing workflow (notification time calculation, lecture creation, reminder registration)
- **FR-003**: System MUST support dual lecture creation modes (existing lectures from catalog, custom lectures)
- **FR-004**: System MUST maintain time handling capabilities (KST timezone, day-of-week + minutes format, 11:55 PM constraints)
- **FR-005**: System MUST preserve authentication mechanisms (x-access-apikey and x-access-token headers)

#### API Endpoint Alignment
- **FR-006**: System MUST use current SNUTT API endpoints as documented in the latest Swagger specification
- **FR-007**: System MUST adapt request/response data structures to match current API schemas
- **FR-008**: System MUST handle any new required parameters or headers introduced in the current API
- **FR-009**: System MUST map existing functionality to appropriate current API endpoints
- **FR-010**: System MUST validate API responses against current expected schemas

#### Backward Compatibility
- **FR-011**: System MUST maintain the same CLI interface and user experience
- **FR-012**: System MUST preserve all configuration file formats and credential management
- **FR-013**: System MUST maintain existing error handling and user feedback mechanisms
- **FR-014**: System MUST continue supporting all previously supported input parameters and validation

#### API Migration Requirements
- **FR-015**: System MUST use existing timetable and lecture API endpoints (no changes to these operations)
- **FR-016**: System MUST continue using x-access-apikey and x-access-token headers for API authentication
- **FR-017**: System MUST use updated reminder API: only PUT /tables/{timetableId}/lecture/{timetableLectureId}/reminder (no DELETE endpoint)
- **FR-017.1**: System MUST adapt to changed request/response body formats for PUT reminder endpoint
- **FR-017.2**: System MUST handle changed response body format for GET /timetable/{timetableId}/lecture/reminders
- **FR-018**: System MUST focus only on existing functionality (no new API features to leverage)
- **FR-019**: System MUST handle reminder DELETE endpoint removal (no longer available)

### Key Entities *(include if feature involves data)*
- **Current API Specification**: Latest version of SNUTT API documentation defining available endpoints and schemas
- **Endpoint Mapping**: Translation layer between existing functionality and current API endpoints
- **Schema Adapter**: Component for converting between existing data formats and current API requirements
- **API Version**: Current version of SNUTT API being targeted for integration
- **Legacy Functionality**: All existing features that must be preserved through API migration
- **Enhanced Capabilities**: New features or improvements enabled by current API structure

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