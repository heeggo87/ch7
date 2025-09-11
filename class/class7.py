# 계산기 클래스 만들기
# 속성: color

# 클래스가 가질수 있는 변수의 종류
# 클래스변수와 인스턴스변수(멤버변수)
# 클래스 변수: 모든 객체의 공통 데이터
# 인스턴스 변수: 객체마다 고유한 데이터

class Calc:
    type = '기본 계산기'
    def __init__(self, color):
        self.calc_color = color
    def add(self, a, b):
        print('결과:', a+b)
    def sub(self, a, b):
        print('결과:', a-b)

# # 클래스 사용하기
# # 계산기 클래스로 객체 생성
# calc = Calc('white')
# calc.add(10, 5)
# calc.sub(10, 5)

# # 첫번째 계산기
# calc1 = Calc('yellow')
# print(calc1.calc_color)
# print(calc1.type)

# # 두번째 계산기
# calc2 = Calc('green')
# print(calc2.calc_color)
# print(calc2.type)

# 새로운 계산기 만들기
# 이전 계산기 상속받기
class NewCalc(Calc):
    calc_type = '공학용 계산기'

    def mul(self, a, b):
        print('계산:', a*b)
    def add(self, a, b): # 부모가 물려준 함수 업그레이드: 메소드 오버라이드
        print('덧셈 결과:', a+b)


# # 새로운 계산기로 객체 생성하기
# new = NewCalc('purple')
# new.add(10,5)
# new.sub(10,5)
# new.mul(10,5)

new1 = NewCalc('pink')
print(new1.calc_color)
print(new1.calc_type)

new2 = NewCalc('blue')
print(new2.calc_color)
print(new2.calc_type) 

# 클래스변수 사용하기
print(NewCalc.calc_type)



