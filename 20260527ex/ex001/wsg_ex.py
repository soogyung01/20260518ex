signUp = 1
signInId = 2
signInPw = 3
종료 = 0

managementAccount = 4
managementMemo = 5
managementMust = 6
userInfo = 7
systemShutdowm = 0

signInedMemberId = ''

members = {} 

flag = True

while flag:
    if signInedMemberId == '':
    # signOut
        menuNum = int(input('1.회원가입  2.ID찾기  3.PW찾기  0.종료'))
    else:
        menuNum = int(input('4.계좌 관리 메뉴  5.메모 관리 메뉴  6.할일 관리 메뉴  7.회원 정보 관리  0.종료'))

    
    if menuNum == signUp:
        while True:
            userId = input('사용하실 ID를 입력해주세요: ')
            if userId in members:
                userInfo = members[userId]
                print("이미 존재하는 ID입니다. 다시 입력해주세요.")
            else:
                break
        userPw = input('사용하실 Pw를 입력해주세요: ')
        

    elif menuNum == signInId:
        pass

    elif menuNum == signInPw:
        pass

    elif menuNum == managementAccount:
        pass

    elif menuNum == managementMemo:
        pass

    elif menuNum == managementMust:
        pass

    elif menuNum == userInfo:
        pass

    elif menuNum == systemShutdowm:
        flag = False