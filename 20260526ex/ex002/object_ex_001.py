# # 객체 지향 프로그래밍(oop)이란 객체를 이용하여 프로그램을 만드는 것을 말합니다. 
# # 객체(object)는 쉽게 말해 우리 주변의 마우스, 피아노, 자동차 등과 같은 '사물'을 말합니다.
# # 객체는 속성(attribute)과 기능(funcion)으로 구성되는데, 속성은 객체를 구성하는 요소를 말하고 기능은 객체가 하는 행위를 뜻합니다. 
# # ex) 마우스: 기능-> 커서를 이동한다. 클릭한다.  속성-> 색상, 모양 등

# # 클래스(class)는 한마디로 '객체를 만들기 위한 설계도'이자 '틀'입니다.
# # 객체가 실제로 존재하는 '실체'라면, 클래스는 그것을 만들기 위해 미리 정의해둔 '정리본'입니다.
# # ex) 붕어빵 틀(클래스) -> 붕어빵(객체), 자동차 설계도(클래스) -> 소나타 아반떼(객체),  건축 도면(클래스) -> 63빌딩 집(객체)

# # class(키워드) Class이름:
# # 클래스(객체를 만들기 위한 틀(설계도)) 문법

# # 붕어빵 클래스
# class FishBread:    # 클래스 선언

#     # 속성(attribute)
#     def __init__(self, f, b):
#         self.flour = f
#         self.bean = b

#     # 기능(funcion, method)
#     def makeFishBread(self):
#         print('붕어빵 제조')

# # 붕어빵 클래스로부터 객체를 만들어 봅시다.(객체 생성)
# myFishBread = FishBread('팥', '밀가루')
# friendFishBread = FishBread('호박', '쌀')
# hisFishBread = FishBread('꿀', '밀가루')

# print(f'내 붕어빵의 속 내용물: {myFishBread.flour}')  # 팥
# print(f'내 붕어빵의 반죽: {myFishBread.bean}')       # 밀가루

# print(f'친구 붕어빵의 속 내용물: {friendFishBread.flour}')  # 호박
# print(f'친구 붕어빵의 반죽: {friendFishBread.bean}')       # 쌀 

# # 계산기 클래스
# class Calculator:

#     # 속성
#     def __init__(self, n1, n2):
#         self.num1 = n1
#         self.num2 = n2

#     # 기능
#     def add(self):
#         print(f'add: {self.num1 + self.num2}')

#     def sub(self):
#         print(f'sub: {self.num1 - self.num2}')

#     def mul(self):
#         print(f'mul: {self.num1 * self.num2}')

#     def div(self):
#         print(f'div: {self.num1 / self.num2}')

# myCalculator = Calculator(10, 20)
# friendCalculator = Calculator(100, 200)

# myCalculator.add()
# myCalculator.sub()
# myCalculator.mul()
# myCalculator.div()

# friendCalculator.add()
# friendCalculator.sub()
# friendCalculator.mul()
# friendCalculator.div()

# # 인간 클라스
# class Human:
#     # 속성
#     def __init__(self, height, weight):
#         self.height = height
#         self.weight = weight

#     # 기능
#     def walk(self):
#         print('걷자!')

#     def run(self):
#         print('뛰자!')

#     def printMyInfo(self):
#         print(f'나의 신장: {self.height}')
#         print(f'나의 체중: {self.weight}')

# human1 = Human(188, 87)
# human2 = Human(165, 49)

# human1.printMyInfo()
# human2.printMyInfo()

# human1 = human2
# human1.printMyInfo()  # 165, 49

# human1.height = 200
# human1.weight = 39

# human2.printMyInfo()



