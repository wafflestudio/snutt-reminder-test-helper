# Feature Specification: SNUTT Lecture Reminder Testing CLI

**Feature Branch**: `001-snutt-api-cli`
**Created**: 2025-09-27
**Status**: Draft
**Input**: User description: "이 프로젝트는 SNUTT의 '강의 리마인더' 기능을 테스트하기 위해 API를 쏘는 CLI 프로그램이야. 사용자는 API의 base url, 알림을 받을 시각(현재 시각으로부터 상대 시간), 시간 오프셋,  강의 이름, 유저id, 학기를 입력하면, 해당 학기의 대표시간표(없다면 새로 생성)에  (1) 해당 시각 - 오프셋에 시작하는 강의를 생성하고 (2) 해당 강의의 시작 시각 + 오프셋에 리마인더를 등록하는 동작을 하면 돼. API 스펙은 https://snutt-api-dev.wafflestudio.com/webjars/swagger-ui/index.html 를 참고하면 돼."

## Clarifications

### Session 2025-09-27
- Q: How should the CLI authenticate with the SNUTT API? → A: Bearer token with x-access-apikey and x-access-token headers, stored in configuration file
- Q: What time zone should the system use for all time calculations? → A: KST with times expressed as day of week and minutes from midnight
- Q: What should be the default duration for lectures when not specified? → A: 60 minutes, but adjust if end time would exceed 11:55 PM
- Q: How should users specify the relative notification time in the CLI? → A: Minutes only (e.g., "30" for 30 minutes from now)
- Q: How are reminders delivered to users in the SNUTT system? → A: FCM Push

---

## User Scenarios & Testing *(mandatory)*

### Primary User Story
A user wants to test SNUTT's lecture reminder functionality by using a command-line tool that automatically creates a lecture in a timetable and sets up a reminder for that lecture. The user provides all necessary parameters through the CLI, and the system handles the complex workflow of timetable management and reminder scheduling.

### Acceptance Scenarios
1. **Given** a user has valid SNUTT credentials and semester information, **When** they run the CLI with all required parameters (API base URL, notification time, time offset, lecture name, user ID, semester), **Then** the system creates a lecture in the representative timetable and registers a reminder
2. **Given** no representative timetable exists for the specified semester, **When** the CLI runs, **Then** the system creates a new representative timetable before adding the lecture
3. **Given** valid parameters are provided, **When** the lecture creation is successful, **Then** a reminder is automatically registered for the calculated time (lecture start time + offset)
4. **Given** the user provides a relative notification time, **When** the system calculates the lecture start time, **Then** it correctly subtracts the time offset from the notification time to determine when the lecture should start

### Edge Cases
- What happens when the API base URL is invalid or unreachable?
- How does the system handle authentication failures with the provided user ID?
- What occurs when the calculated lecture time conflicts with existing lectures?
- How does the system respond when reminder registration fails after successful lecture creation?
- What happens when the semester format is invalid or the semester doesn't exist?

## Requirements *(mandatory)*

### Functional Requirements
- **FR-001**: System MUST accept user input for API base URL, notification time (in minutes from current time), time offset, lecture name, user ID, and semester information
- **FR-002**: System MUST calculate the lecture start time by subtracting the time offset from the notification time using KST
- **FR-003**: System MUST convert all times to day-of-week and minutes-from-midnight format for API interactions
- **FR-004**: System MUST retrieve or create a representative timetable for the specified semester
- **FR-005**: System MUST create a lecture entry in the timetable with the calculated start time and provided lecture name
- **FR-005.1**: System MUST set lecture duration to 60 minutes by default
- **FR-005.2**: System MUST adjust lecture duration if end time would exceed 11:55 PM (1435 minutes from midnight)
- **FR-006**: System MUST register a reminder for the lecture at the calculated reminder time (lecture start + offset)
- **FR-006.1**: System MUST configure reminders to be delivered via FCM Push notifications
- **FR-007**: System MUST authenticate with the SNUTT API using bearer token authentication (x-access-apikey and x-access-token headers)
- **FR-008**: System MUST provide clear feedback on the success or failure of each operation step
- **FR-009**: System MUST handle the case where no representative timetable exists by creating one automatically
- **FR-010**: System MUST validate input parameters before making API calls
- **FR-010.1**: System MUST validate that notification time is provided as a positive integer representing minutes
- **FR-011**: System MUST log all API interactions for debugging and testing purposes
- **FR-012**: System MUST store and manage API credentials securely in a configuration file
- **FR-013**: System MUST include x-access-apikey and x-access-token headers in all API requests


### Key Entities *(include if feature involves data)*
- **Timetable**: Represents a user's course schedule for a specific semester, contains multiple lectures
- **Lecture**: Individual class entry with name, start time, duration, and associated with a timetable
- **Reminder**: Notification scheduled for a specific time related to a lecture
- **Semester**: Time period identifier used to organize timetables
- **User**: SNUTT user account identified by user ID with associated timetables and reminders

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
