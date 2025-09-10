# Book 클래스를 만들어 주세요 - 기능: read()
# EBook 클래스를 만들어 주세요 - 기능: download()
# EBook 클래스에서 Book을 상속받고
# EBook이 가지고 있는 모든 기능을 실행
class Book:
    def read(self):
        print('책을 읽습니다.')
class EBook(Book):
    def download(self):
        print('전자책을 다운로드합니다')

b = EBook()
b.read()
b.download()

# Monster 캘르스를 만들어 주세요 - 기능: attack()
# slime 클래스를 만들어 주세요 - 기능: jump_attack()
# Slime 클래스에서 Monster를 상속받고
# Slime이 가지고 있는 모든 기능을 실행

class Monster:
    def attack(self):
        print('몬스터가 기본 공격을 합니다!')
class Slime(Monster):
    def jump_attack(self):
        print('슬라임이 점프해서 몸통 박치기를 합니다!')

M = Slime()
M.attack()
M.jump_attack()