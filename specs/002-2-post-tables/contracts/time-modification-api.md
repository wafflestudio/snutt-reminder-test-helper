# API Contract: Lecture Time Modification

**Endpoint**: `PUT /tables/{timetableId}/lecture/{timetableLectureId}`
**Purpose**: Modify the timing of an existing lecture in a timetable

## Request

### Path Parameters
- `timetableId` (string, required): ID of the timetable containing the lecture
- `timetableLectureId` (string, required): ID of the lecture within the timetable

### Headers
- `x-access-apikey` (string, required): API key for authentication
- `x-access-token` (string, required): Access token for authentication
- `Content-Type`: `application/json`

### Request Body
```json
{
  "title": "string (optional)",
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
- `class_time.day`: Integer 0-6 (Monday=0, Sunday=6)
- `class_time.start`: Integer 0-1435 (minutes from midnight)
- `class_time.len`: Positive integer (duration in minutes)
- End time (`start + len`) must not exceed 1435 (11:55 PM)

## Response

### Success Response (200 OK)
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
  "error": "LECTURE_NOT_FOUND",
  "message": "The specified lecture does not exist in the timetable"
}
```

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
  "message": "The new lecture time conflicts with existing lectures in the timetable"
}
```

## Usage Example

### Request
```bash
PUT /tables/12345/lecture/timetable_lecture_456
Content-Type: application/json
x-access-apikey: your-api-key
x-access-token: your-access-token

{
  "class_time": [
    {
      "day": 2,
      "start": 660,
      "len": 75,
      "place": "Building B Room 202"
    }
  ]
}
```

### Response
```json
{
  "id": "timetable_lecture_456",
  "title": "Introduction to Computer Science",
  "instructor": "Prof. Kim",
  "credit": 3,
  "academic_year": "2024",
  "semester": 1,
  "course_number": "CS101",
  "lecture_number": "001",
  "class_time": [
    {
      "day": 2,
      "start": 660,
      "len": 75,
      "place": "Building B Room 202"
    }
  ],
  "color": "#FF6B6B",
  "remark": "Important class"
}
```