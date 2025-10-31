#!/usr/bin/env python3
"""
SNUTT Lecture Reminder Testing Script

A simple script to test SNUTT's lecture reminder functionality by:
1. Creating lectures in timetables (custom or existing)
2. Setting reminders for those lectures
3. Using only validated API endpoints

All errors result in immediate termination with full API response display.
"""

import json
import sys
from datetime import datetime, timedelta
from typing import Dict, Any, Optional

import requests
from dateutil import tz


def main():
    """Main execution flow"""
    print("Starting SNUTT Lecture Reminder Testing Script...")
    print("=" * 50)

    try:
        # Step 1: Load and validate configuration
        print("Step 1: Loading configuration...")
        config = load_configuration()
        print("✓ Configuration loaded and validated")

        # Step 2: Calculate lecture timing
        print("\nStep 2: Calculating lecture time...")
        lecture_time = calculate_lecture_time(config)
        print("✓ Lecture timing calculated")

        # Step 3: Use provided timetable ID
        print(f"\nStep 3: Using timetable ID: {config['timetable_id']}")
        timetable_id = config['timetable_id']
        print("✓ Timetable retrieved")

        # Step 4: Create lecture based on mode
        print(f"\nStep 4: Creating {config['lecture_mode']} lecture...")
        lecture_id = create_lecture(config, timetable_id, lecture_time)
        print("✓ Lecture created")

        # Step 5: Set reminder
        print("\nStep 5: Setting reminder...")
        set_reminder(config, timetable_id, lecture_id, lecture_time)
        print("✓ Reminder set")

        print("\n" + "=" * 50)
        print("🎉 Script completed successfully!")
        print("All operations completed without errors.")
        sys.exit(0)

    except KeyboardInterrupt:
        print("\n\nScript interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Script failed with unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def load_configuration() -> Dict[str, Any]:
    """Load API configuration from config.json and get user inputs"""
    # Load API credentials from config.json
    try:
        with open('config.json', 'r') as f:
            api_config = json.load(f)
    except FileNotFoundError:
        print("ERROR: config.json file not found")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON in config.json: {e}")
        sys.exit(1)

    # Required API fields
    required_api_fields = ['api_base_url', 'x_access_apikey', 'x_access_token', 'timetable_id']
    missing_fields = [field for field in required_api_fields if field not in api_config or not api_config[field]]
    if missing_fields:
        print(f"ERROR: Missing required API fields in config.json: {missing_fields}")
        sys.exit(1)

    # Get user inputs
    print("Please provide the following information:")
    print("-" * 40)

    config = {
        'api_base_url': api_config['api_base_url'],
        'x_access_apikey': api_config['x_access_apikey'],
        'x_access_token': api_config['x_access_token'],
        'timetable_id': api_config['timetable_id']
    }

    # Generate automatic lecture name with current timestamp
    from datetime import datetime
    current_time = datetime.now()
    config['lecture_name'] = f"Test Lecture {current_time.strftime('%m%d_%H%M%S')}"
    print(f"Auto-generated lecture name: {config['lecture_name']}")

    # Get notification time (relative or absolute)
    print("\nNotification time options:")
    print("1. Relative time - minutes from now (e.g., 30)")
    print("2. Absolute time - specific day and time")
    time_option = input("Choose option (1 or 2): ").strip()

    if time_option == "1":
        # Relative time input
        try:
            notification_input = input("Notification time in minutes from now (e.g., 30): ").strip()
            config['notification_minutes'] = int(notification_input)
            if config['notification_minutes'] <= 0:
                print("ERROR: Notification minutes must be positive")
                sys.exit(1)
            config['time_input_mode'] = 'relative'
        except ValueError:
            print("ERROR: Notification minutes must be a valid number")
            sys.exit(1)
    elif time_option == "2":
        # Absolute time input
        print("\nDay of week options:")
        print("1. Monday")
        print("2. Tuesday")
        print("3. Wednesday")
        print("4. Thursday")
        print("5. Friday")
        print("6. Saturday")
        print("7. Sunday")

        try:
            day_choice = input("Choose day (1-7): ").strip()
            day_num = int(day_choice)
            if day_num < 1 or day_num > 7:
                print("ERROR: Please choose a number between 1-7")
                sys.exit(1)
            config['target_day'] = day_num - 1  # Convert to 0-6 format (Monday=0)

            time_input = input("Enter time in HH:MM format (e.g., 14:30): ").strip()
            try:
                hour, minute = map(int, time_input.split(':'))
                if hour < 0 or hour > 23 or minute < 0 or minute > 59:
                    print("ERROR: Invalid time format. Use HH:MM (00:00-23:59)")
                    sys.exit(1)
                config['target_hour'] = hour
                config['target_minute'] = minute
                config['time_input_mode'] = 'absolute'
            except ValueError:
                print("ERROR: Invalid time format. Use HH:MM (e.g., 14:30)")
                sys.exit(1)
        except ValueError:
            print("ERROR: Please enter a valid number for day")
            sys.exit(1)
    else:
        print("ERROR: Please choose 1 for relative or 2 for absolute time")
        sys.exit(1)

    # Get time offset
    print("\nTime offset options:")
    print("1. -10 minutes")
    print("2. 0 minutes")
    print("3. 10 minutes")
    offset_choice = input("Choose time offset (1, 2, or 3): ").strip()

    if offset_choice == "1":
        config['time_offset_minutes'] = -10
    elif offset_choice == "2":
        config['time_offset_minutes'] = 0
    elif offset_choice == "3":
        config['time_offset_minutes'] = 10
    else:
        print("ERROR: Please choose 1, 2, or 3 for time offset")
        sys.exit(1)

    # Get lecture mode
    print("\nLecture creation mode:")
    print("1. custom - Create a new custom lecture")
    print("2. existing - Add an existing lecture from catalog")
    mode_input = input("Choose mode (1 or 2): ").strip()

    if mode_input == "1":
        config['lecture_mode'] = 'custom'
    elif mode_input == "2":
        config['lecture_mode'] = 'existing'
        config['lecture_id'] = input("Lecture ID from catalog: ").strip()
        if not config['lecture_id']:
            print("ERROR: Lecture ID is required for existing mode")
            sys.exit(1)
    else:
        print("ERROR: Please choose 1 for custom or 2 for existing")
        sys.exit(1)

    print("-" * 40)
    return config


def calculate_lecture_time(config: Dict[str, Any]) -> Dict[str, Any]:
    """Calculate lecture timing from configuration parameters"""
    # Get current time in KST
    kst = tz.gettz('Asia/Seoul')
    now = datetime.now(kst)

    if config['time_input_mode'] == 'relative':
        # Calculate notification time (now + notification_minutes)
        notification_time = now + timedelta(minutes=config['notification_minutes'])
    else:  # absolute mode
        # Calculate notification time from absolute day and time
        target_day = config['target_day']
        target_hour = config['target_hour']
        target_minute = config['target_minute']

        # Calculate days until target day
        current_day = now.weekday()
        days_until_target = (target_day - current_day) % 7

        # If target is today but time has passed, schedule for next week
        target_time_today = now.replace(hour=target_hour, minute=target_minute, second=0, microsecond=0)
        if days_until_target == 0 and target_time_today <= now:
            days_until_target = 7

        notification_time = now.replace(hour=target_hour, minute=target_minute, second=0, microsecond=0) + timedelta(days=days_until_target)

    # Calculate lecture start time (notification_time - time_offset_minutes)
    lecture_start_time = notification_time - timedelta(minutes=config['time_offset_minutes'])

    # Convert to SNUTT format
    day_of_week = lecture_start_time.weekday()  # 0=Monday, 6=Sunday
    start_minutes = lecture_start_time.hour * 60 + lecture_start_time.minute

    # Set lecture duration to 60 minutes by default
    duration_minutes = 60
    end_minutes = start_minutes + duration_minutes

    # Adjust if end time would exceed 11:55 PM (1435 minutes)
    if end_minutes > 1435:
        end_minutes = 1435
        duration_minutes = end_minutes - start_minutes
        if duration_minutes <= 0:
            print("ERROR: Calculated lecture time would extend past 11:55 PM and cannot fit")
            sys.exit(3)

    reminder_time = notification_time
    reminder_day = reminder_time.weekday()
    reminder_minutes = reminder_time.hour * 60 + reminder_time.minute

    print(f"Lecture will start at: {_day_name(day_of_week)} {lecture_start_time.strftime('%H:%M')} ({start_minutes} minutes from midnight)")
    print(f"Lecture will end at: {_day_name(day_of_week)} {_minutes_to_time(end_minutes)} ({end_minutes} minutes from midnight)")
    print(f"Reminder will be set for: {_day_name(reminder_day)} {reminder_time.strftime('%H:%M')} ({reminder_minutes} minutes from midnight)")

    return {
        'day_of_week': day_of_week,
        'start_minutes': start_minutes,
        'end_minutes': end_minutes,
        'reminder_day': reminder_day,
        'reminder_minutes': reminder_minutes,
        'lecture_start_time': lecture_start_time,
        'reminder_time': reminder_time
    }




def create_lecture(config: Dict[str, Any], timetable_id: str, lecture_time: Dict[str, Any]) -> str:
    """Create lecture based on mode (custom or existing)"""
    if config['lecture_mode'] == 'custom':
        return _create_custom_lecture(config, timetable_id, lecture_time)
    elif config['lecture_mode'] == 'existing':
        return _create_existing_lecture(config, timetable_id, lecture_time)
    else:
        print(f"ERROR: Unknown lecture mode: {config['lecture_mode']}")
        sys.exit(1)


def _create_custom_lecture(config: Dict[str, Any], timetable_id: str, lecture_time: Dict[str, Any]) -> str:
    """Create custom lecture via POST /tables/{timetableId}/lecture"""
    endpoint = f"/tables/{timetable_id}/lecture?isForced=true"
    url = config['api_base_url'] + endpoint
    headers = _get_auth_headers(config)

    payload = {
        "course_title": config['lecture_name'],
        "instructor": "test instructor",
        "credit": 1,
        "class_time_json": [
            {
                "day": lecture_time['day_of_week'],
                "startMinute": lecture_time['start_minutes'],
                "endMinute": lecture_time['end_minutes'],
                "place": ""
            }
        ],
        "remark": "reamrkkk",
        "colorIndex": 1,
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
    except requests.RequestException as e:
        print(f"Network error calling {endpoint}: {e}")
        sys.exit(2)

    if response.status_code in [200, 201]:
        timetable_data = response.json()

        # Find the newly created lecture in lecture_list
        lecture_list = timetable_data.get('lecture_list', [])

        # Find the lecture that matches our course title and time
        newly_created_lecture = None
        for lecture in lecture_list:
            if (lecture.get('course_title') == config['lecture_name'] and
                lecture.get('class_time_json')):
                # Check if the time matches
                class_times = lecture.get('class_time_json', [])
                for class_time in class_times:
                    if (class_time.get('day') == lecture_time['day_of_week'] and
                        class_time.get('startMinute') == lecture_time['start_minutes']):
                        newly_created_lecture = lecture
                        break
                if newly_created_lecture:
                    break

        if newly_created_lecture and '_id' in newly_created_lecture:
            lecture_id = newly_created_lecture['_id']
            print(f"Custom lecture created with ID: {lecture_id}")
            return lecture_id
        else:
            print("ERROR: Could not find newly created lecture in response")
            print(f"Response data: {json.dumps(timetable_data, indent=2)}")
            sys.exit(2)
    else:
        _handle_api_error(response, endpoint, "POST", payload)


def _create_existing_lecture(config: Dict[str, Any], timetable_id: str, lecture_time: Dict[str, Any]) -> str:
    """Create existing lecture via POST /tables/{timetableId}/lecture/{lectureId}"""
    endpoint = f"/tables/{timetable_id}/lecture/{config['lecture_id']}?isForced=true"
    url = config['api_base_url'] + endpoint
    headers = _get_auth_headers(config)

    try:
        response = requests.post(url, headers=headers)
    except requests.RequestException as e:
        print(f"Network error calling {endpoint}: {e}")
        sys.exit(2)

    if response.status_code in [200, 201]:
        timetable_data = response.json()

        # Find the newly added lecture in lecture_list
        lecture_list = timetable_data.get('lecture_list', [])

        # Find the most recently added lecture (last one in the list that matches our lecture_id)
        newly_added_lecture = None
        for lecture in reversed(lecture_list):  # Check from the end (most recent)
            if lecture.get('lecture_id') == config['lecture_id']:
                newly_added_lecture = lecture
                break

        if newly_added_lecture and '_id' in newly_added_lecture:
            timetable_lecture_id = newly_added_lecture['_id']
            print(f"Existing lecture added with timetable ID: {timetable_lecture_id}")

            # Now modify the time using PUT
            _modify_lecture_time(config, timetable_id, timetable_lecture_id, lecture_time)
            return timetable_lecture_id
        else:
            print("ERROR: Could not find newly added lecture in response")
            print(f"Response data: {json.dumps(timetable_data, indent=2)}")
            sys.exit(2)
    else:
        _handle_api_error(response, endpoint, "POST")


def _modify_lecture_time(config: Dict[str, Any], timetable_id: str, timetable_lecture_id: str, lecture_time: Dict[str, Any]):
    """Modify lecture time via PUT /tables/{timetableId}/lecture/{timetableLectureId}"""
    endpoint = f"/tables/{timetable_id}/lecture/{timetable_lecture_id}?isForced=true"
    url = config['api_base_url'] + endpoint
    headers = _get_auth_headers(config)

    payload = {
        "class_time_json": [
            {
                "day": lecture_time['day_of_week'],
                "startMinute": lecture_time['start_minutes'],
                "endMinute": lecture_time['end_minutes'],
                "place": ""
            }
        ],
    }

    try:
        response = requests.put(url, headers=headers, json=payload)
    except requests.RequestException as e:
        print(f"Network error calling {endpoint}: {e}")
        sys.exit(2)

    if response.status_code == 200:
        print(f"Lecture time modified successfully")
    else:
        _handle_api_error(response, endpoint, "PUT", payload)


def set_reminder(config: Dict[str, Any], timetable_id: str, lecture_id: str, lecture_time: Dict[str, Any]):
    """Set reminder for the created lecture"""
    endpoint = f"/tables/{timetable_id}/lecture/{lecture_id}/reminder"
    url = config['api_base_url'] + endpoint
    headers = _get_auth_headers(config)

    # Create reminder payload - updated based on SNUTT API format
    option_map = {
        -10: "TEN_MINUTES_BEFORE",
        0: "ZERO_MINUTE",
        10: "TEN_MINUTES_AFTER"
    }
    payload = {
        "option": option_map[config['time_offset_minutes']]
    }

    print(f"Setting reminder with payload: {payload}")

    try:
        response = requests.put(url, headers=headers, json=payload)
    except requests.RequestException as e:
        print(f"Network error calling {endpoint}: {e}")
        sys.exit(2)

    if response.status_code == 200:
        print(f"Reminder set successfully")
        print(f"Reminder offset: {config['time_offset_minutes']} minutes")
    else:
        _handle_api_error(response, endpoint, "PUT", payload)


def _day_name(day_of_week: int) -> str:
    """Convert day of week number to name"""
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    return days[day_of_week]


def _minutes_to_time(minutes: int) -> str:
    """Convert minutes from midnight to HH:MM format"""
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours:02d}:{mins:02d}"


def _datetime_to_snutt_format(dt: datetime) -> Dict[str, int]:
    """Convert datetime to SNUTT format (day_of_week, minutes_from_midnight)"""
    return {
        'day': dt.weekday(),  # 0=Monday, 6=Sunday
        'start_time': dt.hour * 60 + dt.minute,
        'end_time': dt.hour * 60 + dt.minute + 60  # Default 60 minutes duration
    }


def _get_auth_headers(config: Dict[str, Any]) -> Dict[str, str]:
    """Get authentication headers for SNUTT API"""
    return {
        'x-access-apikey': config['x_access_apikey'],
        'x-access-token': config['x_access_token'],
        'Content-Type': 'application/json'
    }


def _handle_api_error(response: requests.Response, endpoint: str, method: str, request_body: Any = None):
    """Handle API errors by displaying response and exiting"""
    print(f"API ERROR: {method} {endpoint}")
    print(f"Status Code: {response.status_code}")
    if request_body is not None:
        print(f"Request Body: {json.dumps(request_body, indent=2)}")
    print(f"Response Headers: {dict(response.headers)}")
    print(f"Response Body: {response.text}")
    sys.exit(2)


if __name__ == "__main__":
    main()