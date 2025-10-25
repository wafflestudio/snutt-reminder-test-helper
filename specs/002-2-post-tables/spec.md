# Feature Specification: Dual Lecture Creation Mode Enhancement

**Feature Branch**: `002-2-post-tables`
**Created**: 2025-09-27
**Status**: Draft
**Input**: User description: "추가 스펙이 있어. 강의 생성은 2가지 종류가 있어. 실제 강의를 추가하거나(POST /tables/{timetableId}/lecture/{lectureId}), 커스텀 강의를 추가할 수 있어(POST /tables/{timetableId}/lecture). 사용자는 두 종류 중에서 골라서 강의를 생성할 수 있어야 해. 실제 강의를 추가하는 경우 lectureId를 입력받아서 강의를 추가하고, PUT /tables/{timetableId}/lecture/{timetableLectureId}으로 시간을 입력받은 시간으로 수정해."

## Clarifications

### Session 2025-09-27
- Q: How should the system verify lecture ID validity? → A: Attempt to add and handle API error response
- Q: Are there different permission requirements for existing vs custom lectures? → A: Same permissions required for both modes
- Q: What should happen when modified times conflict with existing lectures? → A: 기존 강의와 시간이 겹친다면 API 에러가 발생할 것이고, 별도의 핸들링 하지 않아도 됨
- Q: Are custom lectures saved to a global catalog or only to the user's timetable? → A: Only to user's timetable (private)

---

## User Scenarios & Testing *(mandatory)*

### Primary User Story
A user wants to create lectures in their timetable using two different methods: adding existing lectures from a course catalog or creating custom lectures from scratch. When adding existing lectures, the user should be able to specify the lecture ID and then modify the timing to match their preferred schedule. When creating custom lectures, the user should be able to define all lecture details directly.

### Acceptance Scenarios
1. **Given** a user wants to add an existing lecture, **When** they choose "existing lecture" mode and provide a lecture ID, **Then** the system adds the lecture to the timetable and allows time modification
2. **Given** a user wants to create a custom lecture, **When** they choose "custom lecture" mode and provide lecture details, **Then** the system creates a new custom lecture with the specified details
3. **Given** an existing lecture has been added, **When** the user modifies the lecture timing, **Then** the system updates the lecture schedule to the new specified time
4. **Given** a user is presented with lecture creation options, **When** they must choose between existing and custom, **Then** the system clearly presents both options with appropriate input requirements

### Edge Cases
- What happens when the provided lecture ID doesn't exist in the system?
- How does the system handle time conflicts when modifying existing lecture schedules?
- What occurs when required lecture details are missing for custom lecture creation?
- How does the system respond when the timetable ID is invalid or inaccessible?
- What happens when time modification fails after successfully adding an existing lecture?

## Requirements *(mandatory)*

### Functional Requirements
- **FR-001**: System MUST provide users with a choice between two lecture creation modes: existing lecture and custom lecture
- **FR-002**: System MUST accept lecture ID input when user selects existing lecture mode
- **FR-003**: System MUST add existing lectures to timetables using the provided lecture ID
- **FR-004**: System MUST allow users to modify timing of existing lectures after addition
- **FR-005**: System MUST update lecture schedules using the specified new timing parameters
- **FR-006**: System MUST accept lecture details (name, timing, etc.) when user selects custom lecture mode
- **FR-007**: System MUST create custom lectures directly in the timetable with provided details
- **FR-008**: System MUST validate timetable access permissions for both lecture creation modes
- **FR-009**: System MUST provide clear feedback on successful lecture creation for both modes
- **FR-010**: System MUST handle failures gracefully with appropriate error messages

#### Additional Requirements
- **FR-011**: System MUST validate lecture ID existence by attempting to add and handling API error responses appropriately
- **FR-012**: System MUST handle permission levels using same permissions for both existing and custom lecture creation modes
- **FR-013**: System MUST handle time conflicts through API error responses without additional custom conflict resolution logic
- **FR-014**: System MUST store custom lectures only in the user's private timetable (not in global catalog)

### Key Entities *(include if feature involves data)*
- **Existing Lecture**: Pre-defined lecture from course catalog with lecture ID, standard timing, and course information
- **Custom Lecture**: User-created lecture with user-specified details, timing, and custom attributes
- **Timetable Lecture**: Lecture instance within a specific timetable, can be either existing or custom type
- **Lecture Mode**: Selection state determining whether user is creating existing or custom lecture
- **Time Modification**: Update operation to change existing lecture timing within timetable context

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