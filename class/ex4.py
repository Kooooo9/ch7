# 동물 클래스 만들기
class Animal:
    def bark(self):
        print('동물이 소리를 낸다')

# 강아지 클래스 만들기
# 상속으로 함수 추가하기
# 부모한테 물려받은 함수를
# 자식클래스에 맞게 고치기
class Dog(Animal):
    def bark(self):
        print('멍멍')

# 객체 생성
dog = Dog()
# 객체가 가지고 있는 기능 사용하기
dog.bark() #동물이 소리를 낸다
     
# 고양이 클래스 만들기
class Cat(Animal):
    def bark(self):
        print('야옹~')

cat = Cat()
cat.bark()