from datetime import datetime
import config            # 설정 파일 (DB_FILE 경로 등 포함)
from database import save_db, load_db

# [데이터 구조 정의]
class Todo:
    def __init__(self, tit, exp):
        self.tit = tit
        self.exp = exp
        self.mustComplete = False

class User:
    def __init__(self, userName, u_pw, userMail, userPhone):
        self.userName = userName
        self.u_pw = u_pw
        self.userMail = userMail
        self.userPhone = userPhone
        self.userAccount = None
        self.managementMemo = []
        self.managementMust = []

# [시스템 초기화]
db = load_db(User, Todo) # 프로그램 시작 시 데이터 불러오기
cur_u = None             # 현재 로그인된 사용자 객체 저장 변수

# 1. 회원 가입 (signUp)
def signUp():
    print("\n--- [회원 가입 (signUp)] ---")
    u_id = input("사용할 아이디 입력: ")

    if u_id in db:
        print("에러: 이미 존재하는 아이디입니다.")
    return

    u_pw = input("비밀번호 입력: ")
    userName = input("이름 입력: ")
    userMail = input("메일 주소 입력: ")
    userPhone = input("전화번호 입력 (ex: 010-1234-5678): ")

    # User 객체 생성 및 db 딕셔너리에 추가
    db[u_id] = User(userName, u_pw, userMail, userPhone)

    # 데이터베이스 파일에 즉시 저장
    save_db(db)
    print(f"\n축하합니다, {userName}님! 회원가입이 완료되었습니다.")

# 2. 로그 인 (signIn)
def signIn():
    global cur_u
    print("\n--- [로그 인 (signIn)] ---")
    u_id = input("아이디: ")
    u_pw = input("비밀번호: ")

    if u_id in db and db[u_id].u_pw == u_pw:
        cur_u = db[u_id]
        cur_u.u_id = u_id  # 추후 이체 등을 위해 ID 정보를 객체에 임시 유지
        print(f"\n로그인 성공! {cur_u.userName}님 환영합니다.")
    else:
        print("\n에러: " + config.MSG["FAIL_AUTH"]) # config에 정의된 에러 메시지 사용

# 3. 메인 메뉴 (Main Loop)
def main():
    global cur_u
    while True:
        if cur_u is None:
            # 로그아웃 상태의 메인 메뉴
            print("\n======= [ 환영합니다 ] =======")
            print("1. 회원 가입 (signUp)")
            print("2. 로그 인 (signIn)")
            print("3. 프로그램 종료 (Exit)")
            print("==============================")
            sel = input("선택: ")

            if sel == '1':
                signUp()
            elif sel == '2':
                signIn()
            elif sel == '3':
                save_db(db) # 종료 전 안전하게 한 번 더 저장
                print("프로그램을 종료합니다.")
                break
            else:
                print("잘못된 입력입니다.")
        else:
            # 로그인 성공 후 메인 메뉴
            print(f"\n======= [ {cur_u.userName}님 메뉴 ] =======")
            print("1. 계좌 관리 (managementAccount)")
            print("2. 로그 아웃 (signOut)")
            print("0. 프로그램 종료 (Exit)")
            print("====================================")
            sel = input("선택: ")

            if sel == '1':
                # 이전 단계에서 만든 managementAccount() 함수 연결 가능
                print("\n(계좌 관리 메뉴로 이동합니다...)")
            elif sel == '2':
                cur_u = None
                print("\n로그아웃 되었습니다.")
            elif sel == '0':
                save_db(db)
                print("데이터를 저장하고 종료합니다.")
                break

if __name__ == "__main__":
    main()  #메인