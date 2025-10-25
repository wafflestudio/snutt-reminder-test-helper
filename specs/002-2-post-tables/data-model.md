# Data Model: Dual Lecture Creation Mode Enhancement

**Date**: 2025-10-25
**Feature**: 002-2-post-tables

## Core Entities

### LectureMode
**Purpose**: Represents the user's choice of lecture creation method
**Fields**:
- `mode_type`: Enum["existing", "custom"] - The selected creation mode
- `selected_at`: datetime - When the mode was selected

**Validation Rules**:
- mode_type must be one of the valid enum values
- selected_at must be a valid datetime

### ExistingLectureRequest
**Purpose**: Parameters for adding an existing lecture from the catalog
**Fields**:
- `lecture_id`: str - ID of the lecture in the course catalog
- `timetable_id`: str - Target timetable ID
- `time_offset`: Optional[int] - Minutes to offset from original time

**Validation Rules**:
- lecture_id must be non-empty string
- timetable_id must be non-empty string
- time_offset must be positive integer if provided

**State Transitions**:
1. Created -> API Submission -> Success/Failure
2. If successful and time_offset provided -> Time Modification Request

### CustomLectureRequest
**Purpose**: Parameters for creating a custom lecture
**Fields**:
- `name`: str - Custom lecture name
- `timetable_id`: str - Target timetable ID
- `start_time`: dict - Start time with day and minutes
- `duration`: int - Lecture duration in minutes (default 60)
- `color`: Optional[str] - Display color for the lecture

**Validation Rules**:
- name must be non-empty string, max 100 characters
- timetable_id must be non-empty string
- start_time.day must be integer 0-6 (Mon-Sun)
- start_time.minutes must be integer 0-1435 (24h in minutes)
- duration must be positive integer, max 1435
- End time (start + duration) must not exceed 1435 (11:55 PM)

### TimeModificationRequest
**Purpose**: Parameters for modifying existing lecture timing
**Fields**:
- `timetable_lecture_id`: str - ID of the lecture within the timetable
- `new_start_time`: dict - New start time with day and minutes
- `duration`: Optional[int] - New duration if different

**Validation Rules**:
- timetable_lecture_id must be non-empty string
- new_start_time follows same rules as CustomLectureRequest.start_time
- duration validation same as CustomLectureRequest if provided

## API Response Models

### LectureCreationResponse
**Purpose**: Response from lecture creation API calls
**Fields**:
- `success`: bool - Whether the operation succeeded
- `timetable_lecture_id`: Optional[str] - ID of created lecture if successful
- `error_message`: Optional[str] - Error details if failed
- `error_code`: Optional[str] - API error code if failed

### TimeModificationResponse
**Purpose**: Response from time modification API calls
**Fields**:
- `success`: bool - Whether the modification succeeded
- `updated_lecture`: Optional[dict] - Updated lecture details if successful
- `error_message`: Optional[str] - Error details if failed

## Relationships

```
LectureMode
├── ExistingLectureRequest (when mode_type="existing")
│   └── TimeModificationRequest (when time_offset provided)
└── CustomLectureRequest (when mode_type="custom")
```

## Data Flow

### Existing Lecture Flow
1. User selects "existing" mode
2. ExistingLectureRequest created with lecture_id and optional time_offset
3. API call to POST /tables/{timetableId}/lecture/{lectureId}
4. If successful and time_offset provided:
   - Create TimeModificationRequest
   - API call to PUT /tables/{timetableId}/lecture/{timetableLectureId}

### Custom Lecture Flow
1. User selects "custom" mode
2. CustomLectureRequest created with all lecture details
3. API call to POST /tables/{timetableId}/lecture
4. Single operation, no time modification needed