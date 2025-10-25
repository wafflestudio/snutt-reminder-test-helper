# API Contract: Custom Lecture Creation

**Endpoint**: `POST /tables/{timetableId}/lecture`
**Purpose**: Create a custom lecture with user-defined details

## Request

### Path Parameters
- `timetableId` (string, required): ID of the target timetable

### Headers
- `x-access-apikey` (string, required): API key for authentication
- `x-access-token` (string, required): Access token for authentication
- `Content-Type`: `application/json`

### Request Body
```json
{
  "title": "string (required)",
  "instructor": "string (optional)",
  "color": "string (optional)",
  "remark": "string (optional)",
  "class_time": [
    {
      "day": "number (required, 0-6)",
      "start": "number (required, 0-1435)",
      "len": "number (required, positive)",
      "place": "string (optional)"
    }
  ]
}
```

### Field Validation
- `title`: Non-empty string, max 100 characters
- `instructor`: String, max 50 characters
- `color`: Valid hex color code (e.g., "#FF6B6B")
- `class_time.day`: Integer 0-6 (Monday=0, Sunday=6)
- `class_time.start`: Integer 0-1435 (minutes from midnight)
- `class_time.len`: Positive integer (duration in minutes)
- End time (`start + len`) must not exceed 1435 (11:55 PM)

## Response

### Success Response (201 Created)
```json
{
  "id": "string",
  "title": "string",
  "instructor": "string",
  "credit": "number",
  "academic_year": "string",
  "semester": "number",
  "course_number": "string",
  "lecture_number": "string",
  "class_time": [
    {
      "day": "number",
      "start": "number",
      "len": "number",
      "place": "string"
    }
  ],
  "color": "string",
  "remark": "string"
}
```

### Error Responses

#### 400 Bad Request
```json
{
  "error": "INVALID_REQUEST",
  "message": "Invalid lecture data: title is required"
}
```

```json
{
  "error": "INVALID_TIME",
  "message": "Lecture end time exceeds 11:55 PM limit"
}
```

#### 401 Unauthorized
```json
{
  "error": "UNAUTHORIZED",
  "message": "Invalid or missing authentication credentials"
}
```

#### 404 Not Found
```json
{
  "error": "TIMETABLE_NOT_FOUND",
  "message": "The specified timetable does not exist or is not accessible"
}
```

#### 409 Conflict
```json
{
  "error": "TIME_CONFLICT",
  "message": "The lecture time conflicts with existing lectures in the timetable"
}
```

## Usage Example

### Request
```bash
POST /tables/12345/lecture
Content-Type: application/json
x-access-apikey: your-api-key
x-access-token: your-access-token

{
  "title": "Personal Study Time",
  "instructor": "Self-directed",
  "color": "#4ECDC4",
  "remark": "Focus on algorithms",
  "class_time": [
    {
      "day": 1,
      "start": 600,
      "len": 120,
      "place": "Library"
    }
  ]
}
```

### Response
```json
{
  "id": "timetable_lecture_789",
  "title": "Personal Study Time",
  "instructor": "Self-directed",
  "credit": 0,
  "academic_year": "2024",
  "semester": 1,
  "course_number": "CUSTOM",
  "lecture_number": "001",
  "class_time": [
    {
      "day": 1,
      "start": 600,
      "len": 120,
      "place": "Library"
    }
  ],
  "color": "#4ECDC4",
  "remark": "Focus on algorithms"
}
```