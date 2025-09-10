# 자동차 클래스를 만들어주세요
# 속성: 모델명, 색상

# 자동차 객체를 2대 만들고 정보를 출력
# 실행 결과)
# 소나타 흰색
# 아반떼 검정
class Car:
    def __init__(self, carm, color):
        self.car_carm = carm
        self.car_color = color
    def info(self):
        print(f'모델명:{self.car_carm} 색상:{self.car_color}')
car1 = Car('소나타', '흰색')
car1.info()
car2 = Car('아반떼', '검정')
car2.info()

# Order 클래스를 만들어 주세요
# 속성: 주문번호, 상품명, 수량
# 기능: 주문번호와 상품명 출력
# Order 클래스로 객체를 2개 만들고 출력하세요
# 실행결과)
# 101 노트북 3
# 102 마우스 5

class Order:
    def __init__(self, num, product, quantity):
        self.order_num = num
        self.order_product = product
        self.order_quantity = quantity
    def info(self):
        print(f'주문번호:{self.order_num} 상품명:{self.order_product} 수량:{self.order_quantity}')
order1 = Order(101,'노트북',3)
order1.info()
order2 = Order(102,'마우스',5)
order2.info()

