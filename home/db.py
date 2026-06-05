import json
import os
import config  # 설정값(DB_FILE 경로 등)을 가져옵니다.

def save_db(db_data):
    # """메모리 상의 db 딕셔너리를 JSON 파일로 저장 (Serialization)"""
    serialized = {}
    for u_id, user in db_data.items():
        # User 객체를 JSON이 이해할 수 있는 딕셔너리 형태로 변환
        serialized[u_id] = {
            "userName": user.userName,
            "u_pw": user.u_pw,
            "userMail": user.userMail,
            "userPhone": user.userPhone,
            "userAccount": user.userAccount,
            "managementMemo": user.managementMemo,
            # Todo 객체 리스트를 딕셔너리 리스트로 변환 (vars 사용)
            "managementMust": [vars(t) for t in user.managementMust]
        }

    with open(config.DB_FILE, "w", encoding="utf-8") as f:
        # indent=4는 JSON 파일을 메모장으로 열었을 때 가독성을 좋게 만듭니다.
        json.dump(serialized, f, ensure_ascii=False, indent=4)

def load_db(UserClass, TodoClass):
    # """파일에서 데이터를 읽어와서 다시 User/Todo 객체로 복구 (Deserialization)"""
    if not os.path.exists(config.DB_FILE):
        return {} # 파일이 없으면 빈 딕셔너리 반환

    try:
        with open(config.DB_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            recovered = {}
            for u_id, info in data.items():
                # 1. User 객체 생성 및 기본 정보 복구
                user = UserClass(info['userName'], info['u_pw'], info['userMail'], info['userPhone'])
                user.userAccount = info['userAccount']
                user.managementMemo = info['managementMemo']

                # 2. Todo 객체 리스트 복구
                for t_data in info['managementMust']:
                    todo = TodoClass(t_data['tit'], t_data['exp'])
                    todo.mustComplete = t_data['mustComplete']
                    user.managementMust.append(todo)

                recovered[u_id] = user
                return recovered
    except Exception as e:
        print(f"데이터 로드 중 오류 발생: {e}")
        return {}