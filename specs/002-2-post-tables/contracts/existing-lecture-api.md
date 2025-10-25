# API Contract: Existing Lecture Creation

**Endpoint**: `POST /tables/{timetableId}/lecture/{lectureId}`
**Purpose**: Add an existing lecture from the course catalog to a timetable

## Request

### Path Parameters
- `timetableId` (string, required): ID of the target timetable
- `lectureId` (string, required): ID of the existing lecture in the course catalog

### Headers
- `x-access-apikey` (string, required): API key for authentication
- `x-access-token` (string, required): Access token for authentication
- `Content-Type`: `application/json`

### Request Body
```json
{
  "color": "string (optional)",
  "remark": "string (optional)"
}
```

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
  "error": "INVALID_LECTURE_ID",
  "message": "The provided lecture ID does not exist in the course catalog"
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
POST /tables/12345/lecture/CS101-001
Content-Type: application/json
x-access-apikey: your-api-key
x-access-token: your-access-token

{
  "color": "#FF6B6B",
  "remark": "Important class"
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
      "day": 1,
      "start": 540,
      "len": 75,
      "place": "Building A Room 101"
    }
  ],
  "color": "#FF6B6B",
  "remark": "Important class"
}
```