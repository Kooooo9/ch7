# 계산기 클래스 만들기

# 클래스가 가질 수 있는 변수의 종류
# 클래스 변수와 인스턴스 변수(멤버 변수)
# 클래스 변수: 모든 객체의 공통 데이터
# 계산기 클래스의 속성: color(색)
# 인스턴스 변수: 객체마다 고유한 데이터
class Calc:
    # 생성자
    # 멤버변수 만드는 방법
    type = '기본 계산기'
    def __init__(self, color):
        # 인스턴스 변수(멤버 변수)
        self.calc_self = color
    # self 매개변수는 기본으로 작성할 것
    def add(self, a, b):
        print('결과:', a+b)
    def sub(self, a, b):
        print('결과:', a-b)

# 새로운 계산기 만들기
# 이전 계산기 상속받기
class NewCalc(Calc):
    clac_type = '공학용 계산기'
    clac_color = ''
    def mul(self, a, b):
        print('계산:', a*b)
    # 자식에 맞게 재정의 => 메소드 오버라이드
    def add(self, a, b):
        print('덧셈 결과:', a+b)

# 새로운 계산기로 객체 생성하기
new = NewCalc('red')
print(new.clac_color)
print(new.clac_type)
new2 = NewCalc('black')
print(new2.clac_color)
print(new2.clac_type)

# 계산기가 가지고 있는 기능 확인


















# # 클래스 사용하기
# # 계산기 클래스로 객체 생성
# calc1 = Calc('white')
# print(calc1.calc_color)
# print(calc1.type)
# # 객체가 가지고 있는 함수 사용하기
# # 객체변수.함수
# calc2 = Calc('red')
# print(calc2.calc_color)
# print(calc2.type)
