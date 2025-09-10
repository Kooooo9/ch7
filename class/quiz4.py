# Animal (동물) 클래스를 만들어주세요
# 기능: eat()
class Animal:
    def eat(self):
        print('동물이 먹습니다')

# Dog 클래스를 만들고, Animal 클래스를 상속 받으세요
# 기능: bark()
class Dog(Animal):
    def bark(self):
        print('강아지가 짖습니다') 
    
# 마지막으로 Dog 객체를 만들고, 모든 기능을 실행하세요
# 실행 결과)
d = Dog()
d.eat()
d.bark()