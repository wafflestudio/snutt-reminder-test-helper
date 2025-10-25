# API Contracts: SNUTT Simple Script

## Authentication Headers
All API calls must include:
```
x-access-apikey: {apikey_value}
x-access-token: {token_value}
```

## 1. Timetable Operations

**Note**: Timetable ID is provided directly by user input, no timetable retrieval endpoint needed.

## 2. Create Custom Lecture

**Endpoint**: `POST /tables/{timetableId}/lecture?isForced=true`
**Purpose**: Add custom lecture to timetable

**Request**:
- Path: `timetableId` (string) - Target timetable ID
- Query: `isForced=true` to force creation
- Headers: Authentication headers + `Content-Type: application/json`
- Body:
```json
{
  "course_title": "lecture_name",
  "class_time_json": [
    {
      "day": day_of_week,
      "startMinute": start_minutes,
      "endMinute": end_minutes,
      "place": ""
    }
  ]
}
```

**Response Success (200/201)**:
Returns full timetable DTO with `lecture_list` containing all lectures including the newly created one.
```json
{
  "_id": "timetable_id",
  "lecture_list": [
    {
      "_id": "lecture_timetable_id",
      "course_title": "lecture_name",
      "class_time_json": [...],
      // ... other lecture fields
    },
    // ... other lectures
  ],
  // ... other timetable fields
}
```

**Error Handling**: Display full response and exit on non-200/201

**Note**: Extract the `_id` from the newly created lecture in `lecture_list` for reminder API calls.

## 3. Add Existing Lecture

**Endpoint**: `POST /tables/{timetableId}/lecture/{lectureId}`
**Purpose**: Add existing lecture from catalog

**Request**:
- Path: `timetableId` (string), `lectureId` (string)
- Headers: Authentication headers

**Response Success (201)**:
```json
{
  "id": "timetable_lecture_id",
  // ... other lecture fields
}
```

**Error Handling**: Display full response and exit on non-201

## 4. Modify Lecture Time

**Endpoint**: `PUT /tables/{timetableId}/lecture/{timetableLectureId}`
**Purpose**: Update lecture timing (used after adding existing lecture)

**Request**:
- Path: `timetableId` (string), `timetableLectureId` (string)
- Headers: Authentication headers + `Content-Type: application/json`
- Body:
```json
{
  "class_time_json": [
    {
      "day": day_of_week,
      "start_time": start_minutes,
      "end_time": end_minutes,
      "place": ""
    }
  ]
}
```

**Response Success (200)**:
```json
{
  "id": "timetable_lecture_id",
  // ... updated lecture fields
}
```

**Error Handling**: Display full response and exit on non-200

## 5. Set Lecture Reminder

**Endpoint**: `PUT /tables/{timetableId}/lecture/{timetableLectureId}/reminder`
**Purpose**: Register reminder for lecture

**Request**:
- Path: `timetableId` (string), `timetableLectureId` (string)
- Headers: Authentication headers + `Content-Type: application/json`
- Body:
```json
{
  "minute": -10 | 0 | 10
}
```

**Response Success (200)**:
```json
{
  "message": "Reminder set successfully"
}
```

**Error Handling**: Display full response and exit on non-200

**Note**: The `minute` field specifies the reminder offset relative to lecture start time:
- `-10`: Reminder 10 minutes before lecture
- `0`: Reminder at lecture start time
- `10`: Reminder 10 minutes after lecture start

## Contract Validation Notes

- All endpoints must be validated against actual SNUTT API documentation
- Response schemas may vary from examples above
- Error responses should be displayed verbatim to user
- No retry logic or error recovery implemented
- Script terminates immediately on any API failure