# Quickstart: SNUTT Lecture Reminder Testing CLI

## Prerequisites

1. **Python 3.11+** installed on your system
2. **SNUTT API credentials** (API key and access token)
3. **Network access** to SNUTT API server

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd SnuttReminderTest

# Install dependencies
pip install -r requirements.txt

# Install the CLI tool
pip install -e .
```

## Configuration

1. **Copy the example configuration file:**
   ```bash
   cp config.yaml.example config.yaml
   ```

2. **Edit config.yaml with your SNUTT credentials:**
   ```yaml
   api:
     base_url: "https://snutt-api-dev.wafflestudio.com"
     api_key: "your-api-key-here"
     access_token: "your-access-token-here"
     timeout: 30

   logging:
     level: "INFO"
   ```

3. **Secure the configuration file:**
   ```bash
   chmod 600 config.yaml
   ```

## Basic Usage

### Test the complete workflow

```bash
# Create a lecture and reminder 30 minutes from now with 10-minute offset
snutt-reminder create \
  --notification-time 30 \
  --time-offset 10 \
  --lecture-name "Test Lecture" \
  --user-id "your-user-id" \
  --semester "2024-1"
```

### Step-by-step validation

```bash
# 1. Test configuration
snutt-reminder config check

# 2. Test API connectivity
snutt-reminder api test

# 3. List existing timetables
snutt-reminder timetables list --semester "2024-1" --user-id "your-user-id"

# 4. Create timetable if needed
snutt-reminder timetables create --semester "2024-1" --title "Test Timetable"

# 5. Add lecture to timetable
snutt-reminder lectures create \
  --timetable-id "timetable-123" \
  --title "Test Lecture" \
  --day 1 \
  --start-time 540 \
  --duration 60

# 6. Create reminder for lecture
snutt-reminder reminders create \
  --lecture-id "lecture-456" \
  --reminder-day 1 \
  --reminder-time 530 \
  --message "Test Lecture starts in 10 minutes"
```

## Validation Tests

### Test Scenario 1: Happy Path
**Goal**: Verify complete workflow with valid inputs

```bash
# Test the main workflow
snutt-reminder create \
  --notification-time 45 \
  --time-offset 15 \
  --lecture-name "Happy Path Test" \
  --user-id "test-user" \
  --semester "2024-1"

# Expected outcome:
# ✅ Configuration loaded successfully
# ✅ Calculated lecture start time: [current_time + 30 minutes]
# ✅ Representative timetable found/created
# ✅ Lecture created successfully
# ✅ Reminder registered successfully
# ✅ Workflow completed
```

### Test Scenario 2: No Representative Timetable
**Goal**: Verify automatic timetable creation

```bash
# Use a semester that doesn't have a representative timetable
snutt-reminder create \
  --notification-time 60 \
  --time-offset 10 \
  --lecture-name "New Timetable Test" \
  --user-id "test-user" \
  --semester "2025-1"

# Expected outcome:
# ✅ No representative timetable found
# ✅ Creating new representative timetable
# ✅ Timetable created successfully
# ✅ Lecture created successfully
# ✅ Reminder registered successfully
```

### Test Scenario 3: Late Evening Edge Case
**Goal**: Verify end time validation (11:55 PM limit)

```bash
# Create lecture that would normally end after 11:55 PM
snutt-reminder create \
  --notification-time 5 \
  --time-offset 0 \
  --lecture-name "Late Evening Test" \
  --user-id "test-user" \
  --semester "2024-1" \
  --debug

# Set system time to 11:30 PM before running
# Expected outcome:
# ✅ Lecture duration adjusted to fit 11:55 PM limit
# ✅ Warning: Duration reduced from 60 to 25 minutes
# ✅ Lecture created with adjusted duration
```

### Test Scenario 4: Invalid Authentication
**Goal**: Verify error handling for auth failures

```bash
# Temporarily modify config.yaml with invalid credentials
snutt-reminder create \
  --notification-time 30 \
  --time-offset 10 \
  --lecture-name "Auth Test" \
  --user-id "test-user" \
  --semester "2024-1"

# Expected outcome:
# ❌ Authentication failed: Invalid API credentials
# ❌ Please check your config.yaml file
```

### Test Scenario 5: Network Timeout
**Goal**: Verify timeout handling

```bash
# Test with very short timeout
snutt-reminder create \
  --notification-time 30 \
  --time-offset 10 \
  --lecture-name "Timeout Test" \
  --user-id "test-user" \
  --semester "2024-1" \
  --timeout 1

# Expected outcome:
# ❌ Request timeout: API call took longer than 1 second
# ❌ Please check your network connection
```

## Debugging

### Enable verbose logging

```bash
# Debug mode with detailed output
snutt-reminder create \
  --notification-time 30 \
  --time-offset 10 \
  --lecture-name "Debug Test" \
  --user-id "test-user" \
  --semester "2024-1" \
  --verbose
```

### Check logs

```bash
# View recent log entries
tail -f ~/.snutt-reminder/logs/application.log

# View specific error logs
grep "ERROR" ~/.snutt-reminder/logs/application.log
```

### Validate configuration

```bash
# Check configuration syntax and values
snutt-reminder config validate

# Show current configuration (sanitized)
snutt-reminder config show
```

## Common Issues

### Issue: "Configuration file not found"
**Solution**:
```bash
cp config.yaml.example config.yaml
# Edit config.yaml with your credentials
```

### Issue: "Invalid semester format"
**Solution**: Use format "YYYY-N" (e.g., "2024-1", "2024-2")

### Issue: "Lecture time conflict"
**Solution**: Choose a different time or remove conflicting lecture

### Issue: "End time exceeds 11:55 PM"
**Solution**: This is handled automatically by duration adjustment

## Performance Benchmarks

Expected performance on typical hardware:

- **Configuration loading**: < 100ms
- **API authentication**: < 500ms
- **Timetable operations**: < 1s
- **Lecture creation**: < 1s
- **Reminder registration**: < 1s
- **Complete workflow**: < 2s

## Success Criteria

After running the quickstart:

✅ CLI tool installed and accessible
✅ Configuration file created and validated
✅ API connectivity confirmed
✅ Complete workflow executed successfully
✅ Lecture created in timetable
✅ Reminder registered with FCM push
✅ All edge cases handled gracefully
✅ Error messages are clear and actionable

## Next Steps

1. **Run automated tests**: `pytest tests/`
2. **Explore CLI help**: `snutt-reminder --help`
3. **Read API documentation**: Check `/contracts/` directory
4. **Contribute**: See development guide in README.md