# 파일을 여는 단계   파일 열기 위해서 open() 함수를 이용합니다. 파일 열기에 성공하면 파일은 객체로 만들어져 메모리에 생성됩니다.
# 문자열을 쓰거나 읽는 단계   write(), read()
# 파일을 닫는 단계  close()

# file = open('D:\wsg\python\\test.txt', 'w')  # 파일을 '쓰기' 모드로 open한다.
# result = file.write('Hello python!')         # 쓰기(write)
# print(f'result: {result}')                   # 13
# file.close()                                 # 파일 닫기(close, 외부자원 해제)

# file = open('D:\wsg\python\\test.txt', 'r')
# readResult = file.read()
# print(f'readResult: {readResult}')
# print(f'readResult type: {type(readResult)}')

# readResult = int(readResult)
# readResult += 1
# print(f'readResult: {readResult}')

# file.close()

# file = open('D:\wsg\python\\test.txt', 'w')  # w-파일이 있으면 열고 없으면 생성 기존 데이터 삭제후 쓰기
# file.write('\nhello~')
# file.close()

# with open('D:\wsg\python\\test.txt', 'a') as file:
#     file.write('\nhello~')

# file = open('D:\wsg\python\\test.txt', 'a')
# file.write('\nhi~')
# file.close()

# 예외 처리(보험)
# 세상에 모든 프로그램은 100% 완벽할 수가 없어요.

try:    
    print(10 / 0)      
except Exception as e:
    print(f'e: {e}')
else:  # 옵션
    print('에러가 발생하지 않으면 실행되는 코드')

finally:
    print('에러가 발생하든 않하든 무조건 실행되는 코드')

print(10 + 20)
print(10 - 20) 
print(10 * 20)

# 예외 처리 기본 문법
# try ~ Exception


