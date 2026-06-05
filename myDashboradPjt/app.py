import config
# from member.member_service import MemberSerive
from member import member_service
# from bank.bank_service import BankService
from memo import memo_service
from bank import bank_service
from todo import todo_service

def main():
    flag = True
    while flag:
            menuNum = int(input('1.MEMBER  2.BANK  3.MEMO  4.TODO  99.SYSTEM-OUT'))
            if menuNum == config.MEMBER_SERVICE:
               #   memberSerive = MemberSerive()
               #   memberSerive.run()
               member_service.MemberSerive().run()
            
            elif menuNum == config.BANK_SERVICE:
               #   bankService = BankService()
               #   bankService.run()
               bank_service.BankService().run()
               
            
            elif menuNum == config.MEMO_SERVICE:
               memo_service.MemoService().run()
            
            elif menuNum == config.TODO_SERVICE:
                 todo_service.TodoService().run()
            
            elif menuNum == config.SYSTEM_OUT:
                 flag = False
            
if __name__ == "__main__":
    main()
