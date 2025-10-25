# Quickstart: SNUTT Simple Script

## Prerequisites
- Python 3.11+
- `requests` library installed
- `python-dateutil` library installed
- Valid SNUTT API credentials

## Setup

1. **Install Dependencies**:
```bash
pip install requests python-dateutil
```

2. **Create Configuration File** (`config.json`):
```json
{
  "_comment": "API credentials for SNUTT - replace with real values",
  "api_base_url": "https://snutt-api-dev.wafflestudio.com/v1",
  "x_access_apikey": "your_api_key_here",
  "x_access_token": "your_access_token_here",
  "timetable_id": "your_timetable_id_here"
}
```

Note: API credentials and timetable ID are stored in config.json. Lecture details will be requested via console input when you run the script.

## Usage

1. **Run the Script**:
```bash
python script.py
```

2. **Provide Required Information**:
The script will prompt you for the following inputs:
- Lecture name
- Notification time in minutes from now (e.g., 30)
- Time offset options (1: -10 minutes, 2: 0 minutes, 3: 10 minutes)
- Lecture creation mode (1 for custom, 2 for existing)
- Lecture ID (if existing mode is selected)

3. **Expected Output**:
```
Starting SNUTT Lecture Reminder Testing Script...
==================================================
Step 1: Loading configuration...
Please provide the following information:
----------------------------------------
Lecture name: Test Lecture
Notification time in minutes from now (e.g., 30): 30

Time offset options:
1. -10 minutes
2. 0 minutes
3. 10 minutes
Choose time offset (1, 2, or 3): 3

Lecture creation mode:
1. custom - Create a new custom lecture
2. existing - Add an existing lecture from catalog
Choose mode (1 or 2): 1
----------------------------------------
✓ Configuration loaded and validated

Step 2: Calculating lecture time...
Lecture will start at: Monday 14:20 (860 minutes from midnight)
Lecture will end at: Monday 15:20 (920 minutes from midnight)
Reminder will be set for: Monday 14:30 (870 minutes from midnight)
✓ Lecture timing calculated

Step 3: Using timetable ID: test_timetable_id
✓ Timetable retrieved

Step 4: Creating custom lecture...
Custom lecture created with ID: def456
✓ Lecture created

Step 5: Setting reminder...
Reminder set successfully
✓ Reminder set

==================================================
🎉 Script completed successfully!
All operations completed without errors.
```

## Test Scenarios

### Scenario 1: Custom Lecture Creation
**Given**: Configuration with `lecture_mode: "custom"`
**When**: Script is executed
**Then**:
- Lecture is created with custom details
- Reminder is set for calculated time
- Script exits with code 0

### Scenario 2: Existing Lecture Addition
**Given**: Configuration with `lecture_mode: "existing"` and valid `lecture_id`
**When**: Script is executed
**Then**:
- Existing lecture is added to timetable
- Lecture time is modified to calculated time
- Reminder is set for calculated time
- Script exits with code 0

### Scenario 3: API Error Handling
**Given**: Invalid credentials in configuration
**When**: Script is executed
**Then**:
- Full API error response is displayed
- Script exits with non-zero code

### Scenario 4: Configuration Validation
**Given**: Missing required fields in config.json
**When**: Script is executed
**Then**:
- Configuration error is displayed
- Script exits with code 1

## Integration Test Validation

1. **Verify Configuration Loading**:
   - Test with valid config.json
   - Test with missing fields
   - Test with invalid JSON

2. **Verify Time Calculations**:
   - Test notification time in future
   - Test edge case near midnight
   - Test time offset calculations

3. **Verify API Interactions**:
   - Test with valid credentials
   - Test with invalid credentials
   - Test with network failures

4. **Verify Dual Lecture Modes**:
   - Test custom lecture creation
   - Test existing lecture addition
   - Test time modification flow

5. **Verify Error Handling**:
   - Test immediate termination on errors
   - Test full response display
   - Test appropriate exit codes

## Troubleshooting

**Config file not found**: Ensure `config.json` exists in script directory
**API authentication failure**: Verify credentials in config file
**Time calculation errors**: Check notification and offset values are positive
**Network errors**: Check API base URL and internet connectivity

## Success Criteria
- Script completes without errors
- Lecture appears in SNUTT timetable
- Reminder is set at correct time
- All API responses are successful