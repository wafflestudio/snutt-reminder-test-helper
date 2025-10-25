# Data Model: Simple Script Conversion

## Core Entities

### ScriptConfiguration
**Purpose**: Holds all configuration parameters for script execution
**Source**: Hybrid - API settings from config.json, user parameters from console input

**API Settings (from config.json)**:
- `api_base_url`: String - SNUTT API base URL
- `x_access_apikey`: String - Authentication header value
- `x_access_token`: String - Authentication header value
- `timetable_id`: String - Direct timetable ID for operations

**User Inputs (from console)**:
- `lecture_name`: String - Name of lecture to create (console input)
- `notification_minutes`: Integer - Minutes from now when notification should occur (console input)
- `time_offset_minutes`: Integer - Offset for reminder timing (-10, 0, or 10 minutes) (console input)
- `lecture_mode`: String - "existing" or "custom" lecture creation mode (console input)
- `lecture_id`: String (optional) - Required when lecture_mode is "existing" (console input)

**Validation Rules**:
- API settings must be present in config.json
- User inputs cannot be empty (except lecture_id for custom mode)
- `notification_minutes` must be positive integer
- `time_offset_minutes` must be one of: -10, 0, or 10
- `lecture_mode` must be either "existing" or "custom"
- `lecture_id` required when `lecture_mode` is "existing"

### LectureTime
**Purpose**: Represents calculated lecture timing in SNUTT format
**Source**: Calculated from ScriptConfiguration

**Fields**:
- `day_of_week`: Integer - 0=Monday through 6=Sunday
- `start_minutes`: Integer - Minutes from midnight (0-1439)
- `end_minutes`: Integer - Minutes from midnight (0-1439)

**Validation Rules**:
- `day_of_week` must be 0-6
- `start_minutes` must be 0-1439
- `end_minutes` must be 0-1439
- `end_minutes` must be greater than `start_minutes`
- `end_minutes` must not exceed 1435 (11:55 PM)

### APIResponse
**Purpose**: Represents raw API response data for error reporting
**Source**: HTTP responses from SNUTT API

**Fields**:
- `status_code`: Integer - HTTP status code
- `headers`: Dict - Response headers
- `body`: String - Raw response body
- `endpoint`: String - API endpoint that was called
- `method`: String - HTTP method used

**Usage**: Displayed to user on any error for debugging

## State Transitions

### Script Execution Flow
```
1. INIT → Load Configuration
   - Read config.json
   - Validate required fields
   - Exit on validation failure

2. CALCULATE → Determine Lecture Timing
   - Calculate lecture start time (notification_time - offset)
   - Convert to KST day-of-week + minutes format
   - Validate time constraints (not past 11:55 PM)

3. AUTHENTICATE → Get Timetable
   - Call timetable API with credentials
   - Create representative timetable if none exists
   - Exit on authentication failure

4. CREATE_LECTURE → Add Lecture to Timetable
   - Branch on lecture_mode:
     - "existing": POST with lecture_id, then PUT to modify time
     - "custom": POST with custom lecture data
   - Exit on creation failure

5. SET_REMINDER → Register Reminder
   - PUT reminder endpoint with calculated reminder time
   - Exit on reminder failure

6. SUCCESS → Display Success Message
   - Report successful completion
   - Exit with code 0
```

### Error States
- **INVALID_CONFIG**: Configuration validation failed → Exit code 1
- **API_ERROR**: Any API call failed → Display response, Exit code 2
- **TIME_ERROR**: Time calculation invalid → Exit code 3

## Simplified Data Handling

**No Persistence**: All data exists only during script execution
**No Caching**: Each run performs fresh API calls
**No State Recovery**: Script terminates immediately on any error
**Minimal Validation**: Basic type and range checking only