# Bus 클래스를 만들어 주세요
# 속성: 노선번호, 누적 승객수
# 같은 버스에 승객을 여러번 태우면 누적 인원수가 계산됩니다.

# 실행 결과)
# 9번 버스에 승객 10명이 탑승했습니다
# 9번 버스에 승객 5명이 탑승했습니다

# class Bus:
#     def __init__(self, num):
#         self.bus_num = num
#         self.cnt = 0
#     def bus(self, num):
#         self.cnt = self.cnt + num
#         print(f'{self.bus_num}에 승객 {num}명이 탑승했습니다')
#         print(f'총 {self.cnt}명')
# b1 = Bus('9번 버스')
# b2 = Bus('111번 버스')

# b1.bus(10)
# b1.bus(5)

# b2.bus(3)
# b2.bus(6)

# Subway 클래스를 만들어주세요
# 속성: 노선번호, 누적승객수, 누적요금
# 1인당 요금: 1500원

# 실행결과)
# 2호선에 승객 5명이 탑승했습니다. (총 5명, 요금 7500원)
class Subway:
    def __init__(self, subway_num, fare=1500):
        self.subway_num = subway_num
        self.cnt1 = 0
        self.fare = fare
        self.total = 0

    def subway(self, subway_num):
        self.cnt1 = self.cnt1 + subway_num
        self.cnt1 += subway_num
        self.total_fare = self.total_fare + (s1*)
        print(f"{self.cnt1}에 승객 {subway_num}명이 탑승했습니다. (총 {self.cnt1})")
s1 = Subway("2호선")
s1.subway(5)
s1.subway(3)

s2 = Subway("9호선")
s2.subway(6)
s2.subway(7)
