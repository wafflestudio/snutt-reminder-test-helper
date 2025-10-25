# Data Model: SNUTT Lecture Reminder Testing CLI

## Core Entities

### Timetable
**Purpose**: Represents a user's course schedule for a specific semester
**Attributes**:
- `id`: str - Unique identifier for the timetable
- `user_id`: str - Associated user identifier
- `semester`: str - Semester identifier (e.g., "2024-1")
- `is_representative`: bool - Whether this is the main timetable for the semester
- `title`: str - Human-readable name for the timetable
- `lectures`: List[Lecture] - List of lectures in this timetable

**Relationships**:
- One-to-many with Lecture
- One-to-many with Reminder (through lectures)
- Many-to-one with User

**Validation Rules**:
- `semester` must match SNUTT semester format
- `user_id` must be non-empty
- Only one representative timetable per user per semester

### Lecture
**Purpose**: Individual class entry within a timetable
**Attributes**:
- `id`: str - Unique identifier for the lecture
- `timetable_id`: str - Associated timetable identifier
- `title`: str - Name/title of the lecture
- `day_of_week`: int - Day of week (0=Monday, 6=Sunday)
- `start_time`: int - Start time in minutes from midnight (0-1439)
- `duration`: int - Duration in minutes
- `end_time`: int - Calculated end time in minutes from midnight
- `instructor`: str - Optional instructor name
- `location`: str - Optional location information

**Relationships**:
- Many-to-one with Timetable
- One-to-many with Reminder

**Validation Rules**:
- `title` must be non-empty
- `day_of_week` must be 0-6
- `start_time` must be 0-1439
- `duration` must be positive
- `end_time` must not exceed 1435 (11:55 PM)
- `end_time` is calculated as `start_time + duration`

**State Transitions**:
- Created → Active (when successfully added to timetable)
- Active → Modified (when lecture details are updated)
- Active → Removed (when deleted from timetable)

### Reminder
**Purpose**: Notification scheduled for a specific time related to a lecture
**Attributes**:
- `id`: str - Unique identifier for the reminder
- `lecture_id`: str - Associated lecture identifier
- `reminder_time`: int - Reminder time in minutes from midnight
- `reminder_day`: int - Day of week for the reminder (0=Monday, 6=Sunday)
- `notification_type`: str - Type of notification (always "FCM_PUSH")
- `message`: str - Reminder message content
- `is_active`: bool - Whether the reminder is active

**Relationships**:
- Many-to-one with Lecture

**Validation Rules**:
- `lecture_id` must reference existing lecture
- `reminder_time` must be 0-1439
- `reminder_day` must be 0-6
- `notification_type` must be "FCM_PUSH"
- `message` must be non-empty

**State Transitions**:
- Scheduled → Active (when successfully registered with SNUTT API)
- Active → Triggered (when notification is sent)
- Active → Cancelled (when reminder is deleted)

### User
**Purpose**: SNUTT user account with associated timetables and reminders
**Attributes**:
- `id`: str - Unique user identifier
- `api_key`: str - API key for authentication
- `access_token`: str - Access token for authentication

**Relationships**:
- One-to-many with Timetable

**Validation Rules**:
- `id` must be non-empty
- `api_key` must be non-empty
- `access_token` must be non-empty

### Configuration
**Purpose**: Application configuration including API credentials and settings
**Attributes**:
- `api_base_url`: str - Base URL for SNUTT API
- `api_key`: str - API key for authentication
- `access_token`: str - Access token for authentication
- `timeout`: int - Request timeout in seconds
- `log_level`: str - Logging level

**Validation Rules**:
- `api_base_url` must be valid URL
- `api_key` and `access_token` must be non-empty
- `timeout` must be positive
- `log_level` must be valid logging level

## Time Calculation Logic

### Input Time Processing
1. **Relative Time Input**: User provides minutes from current time (e.g., "30")
2. **Current Time**: Get current KST time
3. **Notification Time**: Current time + relative minutes
4. **Lecture Start Time**: Notification time - offset
5. **Reminder Time**: Lecture start time + offset

### Time Format Conversions
- **Input**: Minutes from current time (integer)
- **Internal**: Python datetime objects in KST
- **API Format**: Day of week (0-6) + minutes from midnight (0-1439)

### End Time Validation
- Calculate `end_time = start_time + duration`
- If `end_time > 1435` (11:55 PM), adjust duration to `1435 - start_time`
- Minimum duration after adjustment must be at least 5 minutes

## Error Handling

### Validation Errors
- Invalid time ranges (before midnight, after 11:55 PM)
- Invalid semester format
- Missing required fields
- Type mismatches

### API Errors
- Authentication failures (401)
- Resource not found (404)
- Server errors (5xx)
- Network timeouts
- Rate limiting (429)

### Business Logic Errors
- Conflicting lecture times
- Invalid timetable state
- Reminder scheduling failures

## Data Flow

### Create Lecture and Reminder Workflow
1. Validate input parameters
2. Calculate lecture timing in KST
3. Convert to day-of-week + minutes format
4. Retrieve or create representative timetable
5. Create lecture entity with validated times
6. Add lecture to timetable via API
7. Calculate reminder timing
8. Create reminder entity
9. Register reminder via API
10. Return success/failure status

### Configuration Loading
1. Read configuration file (YAML)
2. Validate all required fields
3. Create Configuration entity
4. Cache for session use

### Error Recovery
- Retry failed API calls with exponential backoff
- Rollback lecture creation if reminder registration fails
- Provide detailed error messages for user action