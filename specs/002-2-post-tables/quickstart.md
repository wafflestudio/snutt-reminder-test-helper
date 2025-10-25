# Quickstart: Dual Lecture Creation Mode Enhancement

**Feature**: 002-2-post-tables
**Date**: 2025-10-25

## Prerequisites
- Python 3.11+ installed
- SNUTT API credentials (API key and access token)
- Valid timetable ID for testing

## Installation & Setup

1. **Install Dependencies**
   ```bash
   pip install requests click pydantic python-dateutil pytest
   ```

2. **Configure API Credentials**
   Create a configuration file with your SNUTT API credentials:
   ```json
   {
     "api_base_url": "https://snutt-api-dev.wafflestudio.com",
     "api_key": "your-api-key",
     "access_token": "your-access-token"
   }
   ```

## Usage Examples

### Adding an Existing Lecture
```bash
# Add existing lecture with original timing
python cli.py lecture add-existing CS101-001 --timetable-id 12345

# Add existing lecture with time modification (offset by 60 minutes)
python cli.py lecture add-existing CS101-001 --timetable-id 12345 --time-offset 60
```

### Creating a Custom Lecture
```bash
# Create custom lecture
python cli.py lecture add-custom "Personal Study" \
  --timetable-id 12345 \
  --day 1 \
  --start-time 600 \
  --duration 120 \
  --instructor "Self-directed" \
  --place "Library"
```

## Validation Test Scenarios

### Scenario 1: Existing Lecture Addition
**Test Steps**:
1. Run: `python cli.py lecture add-existing VALID_LECTURE_ID --timetable-id VALID_TIMETABLE_ID`
2. Verify: Lecture appears in timetable with original timing
3. Check: CLI prints success message with lecture details

**Expected Output**:
```
✓ Successfully added existing lecture 'Introduction to Computer Science'
  Instructor: Prof. Kim
  Time: Monday 09:00-10:15
  Lecture ID: timetable_lecture_456
```

### Scenario 2: Existing Lecture with Time Modification
**Test Steps**:
1. Run: `python cli.py lecture add-existing VALID_LECTURE_ID --timetable-id VALID_TIMETABLE_ID --time-offset 60`
2. Verify: Lecture added with modified timing (60 minutes later)
3. Check: CLI prints both creation and modification success

**Expected Output**:
```
✓ Successfully added existing lecture 'Introduction to Computer Science'
✓ Successfully modified lecture timing (+60 minutes)
  New Time: Monday 10:00-11:15
  Lecture ID: timetable_lecture_456
```

### Scenario 3: Custom Lecture Creation
**Test Steps**:
1. Run: `python cli.py lecture add-custom "Study Session" --timetable-id VALID_TIMETABLE_ID --day 1 --start-time 600 --duration 120`
2. Verify: Custom lecture created with specified details
3. Check: CLI prints creation success with custom lecture info

**Expected Output**:
```
✓ Successfully created custom lecture 'Study Session'
  Time: Monday 10:00-12:00
  Duration: 120 minutes
  Lecture ID: timetable_lecture_789
```

### Scenario 4: Error Handling - Invalid Lecture ID
**Test Steps**:
1. Run: `python cli.py lecture add-existing INVALID_LECTURE_ID --timetable-id VALID_TIMETABLE_ID`
2. Verify: CLI shows clear error message
3. Check: Non-zero exit code

**Expected Output**:
```
✗ Error: The provided lecture ID does not exist in the course catalog
  Lecture ID: INVALID_LECTURE_ID
  Please verify the lecture ID and try again.
```

### Scenario 5: Error Handling - Time Conflict
**Test Steps**:
1. Add a lecture to timetable
2. Run: `python cli.py lecture add-custom "Conflicting Lecture" --timetable-id VALID_TIMETABLE_ID --day SAME_DAY --start-time SAME_TIME --duration 60`
3. Verify: CLI shows time conflict error

**Expected Output**:
```
✗ Error: The lecture time conflicts with existing lectures in the timetable
  Conflicting Time: Monday 10:00-11:00
  Please choose a different time slot.
```

## Integration Testing

### API Contract Validation
- Verify all API endpoints respond with expected schemas
- Test authentication with valid and invalid credentials
- Validate error responses match contract specifications

### End-to-End Workflow
1. Start with empty timetable
2. Add existing lecture (verify POST /tables/{id}/lecture/{lectureId})
3. Modify lecture timing (verify PUT /tables/{id}/lecture/{timetableLectureId})
4. Add custom lecture (verify POST /tables/{id}/lecture)
5. Verify all lectures appear in timetable correctly

### Performance Validation
- API response times < 2 seconds per operation
- CLI startup time < 1 second
- Memory usage < 50MB during operation

## Troubleshooting

### Common Issues
- **Authentication Errors**: Verify API key and access token in config
- **Network Timeouts**: Check API base URL and network connectivity
- **Invalid Time Format**: Ensure times are in minutes from midnight (0-1435)
- **Permission Denied**: Verify timetable access permissions

### Debug Mode
Run with verbose output for debugging:
```bash
python cli.py --verbose lecture add-existing CS101-001 --timetable-id 12345
```