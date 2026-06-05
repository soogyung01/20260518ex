# config.py

# 1. 데이터 저장 파일 경로
DB_FILE = "user_db.json"

# 2. 시스템 알림 메시지 정의 (MSG)
MSG = {
    "SUCCESS": "요청하신 작업이 완료되었습니다.",
    "FAIL_AUTH": "아이디 또는 비밀번호가 일치하지 않습니다.",
    "EXIST_ID": "이미 존재하는 아이디입니다.",
    "NO_ACCOUNT": "등록된 계좌가 없습니다. 먼저 계좌를 생성해 주세요.",
    "LOW_BALANCE": "잔액이 부족하여 작업을 진행할 수 없습니다."
}

# 3. 은행 관련 설정 (BANK_CONFIG)
BANK_CONFIG = {
    "MIN_TRANSFER": 1,          # 최소 이체 단위
    "MAX_TRANSFER": 1000000,    # 1회 최대 이체 한도
    "INITIAL_BALANCE": 0        # 계좌 신규 생성 시 초기 잔액
}