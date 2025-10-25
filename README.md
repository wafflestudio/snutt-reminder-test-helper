# SNUTT 강의 알림 테스트 스크립트

SNUTT API를 사용해 강의를 생성하고 알림을 설정하는 테스트용 Python 스크립트입니다.

## 필수 요구사항

- Python 3.11+
- requests 라이브러리
- python-dateutil 라이브러리

## 설치

```bash
pip install -r requirements.txt
```

## 설정

`config.json` 파일을 생성하고 다음과 같이 작성하세요:

```json
{
  "api_base_url": "https://snutt-api-dev.wafflestudio.com/v1",
  "x_access_apikey": "your_api_key_here",
  "x_access_token": "your_access_token_here",
  "timetable_id": "your_timetable_id_here"
}
```

## 사용법

```bash
python script.py
```

스크립트 실행 시 다음과 같은 정보를 입력하라는 프롬프트가 나타납니다:

1. **알림 시간**: 현재 시간으로부터 몇 분 후에 알림을 받을지 (예: 30)
2. **시간 오프셋**: 강의 시간 조정
   - 1: -10분 (일찍 시작)
   - 2: 0분 (정시)
   - 3: +10분 (늦게 시작)
3. **강의 생성 모드**:
   - 1: custom - 새로운 커스텀 강의 생성
   - 2: existing - 기존 강의 카탈로그에서 추가
4. **강의 ID** (existing 모드 선택 시): 추가할 기존 강의의 ID

## 실행 예시

```
Starting SNUTT Lecture Reminder Testing Script...
==================================================
Step 1: Loading configuration...
Please provide the following information:
----------------------------------------
Notification time in minutes from now (e.g., 30): 30

Time offset options:
1. -10 minutes
2. 0 minutes
3. 10 minutes
Choose time offset (1, 2, or 3): 2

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

Step 3: Using timetable ID: your_timetable_id
✓ Timetable retrieved

Step 4: Creating custom lecture...
Custom lecture created with ID: abc123
✓ Lecture created

Step 5: Setting reminder...
Reminder set successfully
✓ Reminder set

==================================================
🎉 Script completed successfully!
All operations completed without errors.
```

## 기능

- **자동 강의명 생성**: 현재 시간을 기반으로 한 고유한 강의명 자동 생성 (예: "Test Lecture 1025_143045")
- **듀얼 모드 지원**: 커스텀 강의 생성 또는 기존 강의 추가 중 선택 가능
- **시간 계산**: 입력받은 알림 시간과 오프셋을 바탕으로 강의 시간 자동 계산
- **KST 시간대 지원**: 한국 표준시 기준으로 시간 처리
- **에러 처리**: API 에러 발생 시 상세한 응답 정보 출력 후 즉시 종료

## 에러 처리

API 호출 중 에러가 발생하면 다음 정보가 출력됩니다:
- HTTP 상태 코드
- 에러 응답 내용
- 요청 본문 (request body)

스크립트는 에러 발생 시 즉시 종료되며, 성공 시 exit code 0, 실패 시 non-zero exit code를 반환합니다.

## 주의사항

- API 인증 정보는 `config.json`에 정확히 입력해야 합니다
- 시간표 ID는 유효한 값이어야 합니다
- 네트워크 연결이 필요합니다
- existing 모드 사용 시 유효한 강의 ID를 입력해야 합니다