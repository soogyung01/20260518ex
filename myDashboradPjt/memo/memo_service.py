import session
import os
import json
from memo import config as memo_config
import config as root_config




class MemoService:
    def __init__(self):
        self.memos = {}
        self.init_database()

    def init_database(self):
        #현재 파일 위치
        BASE_PATH = os.path.dirname(os.path.abspath(__file__))
        print(f'BASE_PATH: {BASE_PATH}')
        #프로젝트 위치 경로
        ROOT_DIR = os.path.dirname(BASE_PATH)
        print(F'ROOT_DIR: {ROOT_DIR}')
        
        #파일 존재 여부
        self.dbFile = os.path.join(ROOT_DIR, 'db', 'memos.json')
        print(f'self.dbFile: {self.dbFile}')

        if not os.path.exists(self.dbFile):
            self.save_memos(self.memos)
        else:
            self.memos = self.load_memos()

    #json 파일 저장
    def save_memos(self, memos):
        with open(self.dbFile, 'w', encoding='utf-8') as f:
            json.dump(memos, f, ensure_ascii=False, indent=4)

    def load_memos(self):
        with open(self.dbFile, 'r', encoding='utf-8') as f:
            return json.load(f)
        
    def isMyMemos(self):
        allMemo = self.load_memos()
        if session.getSignInedMemberId() in allMemo:
            return True
        
        return False



    def run(self):

        if session.getSignInedMemberId() == '':
            print('Please SIGN-IN!!!')
            return
        
        flag = True
        while flag:
            
            if not self.isMyMemos():
                self.memos[session.getSignInedMemberId()] = []
                self.save_memos(self.memos)


            menuNum = int(input('1.WRITE(쓰기)  2.READ(읽기)  3.UPDATE(수정)  4.DELLETE(삭제)  99.SERVICE_OUT(메인메뉴로)'))
            if menuNum == memo_config.WRITE:
                newMemo = input('Write new memo(쓰기): ')

                self.memos = self.load_memos()
                myMemos = self.memos[session.getSignInedMemberId()]
                myMemos.insert(0, newMemo)

                self.save_memos(self.memos)
                print('WRITE SUCCESS!!')

                if root_config.DEV_MOD:
                    print(f'self.load_memos: {self.load_memos}')

            elif menuNum == memo_config.READ:
                self.memos = self.load_memos()
                myMemos = self.memos[session.getSignInedMemberId()]
                for idx, memo in enumerate(myMemos):
                    print(f'[{idx + 1}] {memo}')

            elif menuNum == memo_config.UPDATE:
                self.memos = self.load_memos()
                myMemos = self.memos[session.getSignInedMemberId()]
                for idx, memo in enumerate(myMemos):
                    print(f'[{idx + 1}] {memo}')

                selectedNumber = int(input('Please select the nember to modify: '))
                memo = input('Edit memo: ')
                myMemos[selectedNumber - 1] = memo

                self.save_memos(self.memos)
                print('MODIFY SUCCESS!!')

                if root_config.DEV_MOD:
                    print(f'self.load_memos: {self.load_memos}')


            elif menuNum == memo_config.DELLETE:
                self.memos = self.load_memos()
                myMemos = self.memos[session.getSignInedMemberId()]
                for idx, memo in enumerate(myMemos):
                    print(f'[{idx + 1}] {memo}')

                selectedNumber = int(input('Please select the nember to dellete: '))
                myMemos.pop(selectedNumber - 1)
                self.save_memos(self.memos)

                if root_config.DEV_MOD:
                    print(f'self.load_memos: {self.load_memos}')




            elif menuNum == memo_config.SERVICE_OUT:
                flag = False


if __name__ == "__main__":
    memoService = MemoService()
    memoService.run()