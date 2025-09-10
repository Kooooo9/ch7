# 도서정보를 저장하기 위한 클래스 만들기
# 속성: 제목, 저자, 가격
# 기능: x
class Book:
    # 클래스에 속성을 넣는 방법
    # setdata같은 함수 또는 생성자
    def __init__(self, title, author, price):
        # 외부에서 전달받은 값을 멤버변수에 저장
        # book 클래스에 book_title 멤버 변수 추가
        self.book_author = author
        self.book_title = title
        self.book_price = price
    def info(self):
        print(f'제목:{self.book_title} 가격:{self.book_price} 저자:{self.book_author}')

# book 클래스로 책 3권 만들기
# 객체 생성시 생성자 함수가 호출됨
# 객체 생성시 책 정보를 입력
book1 = Book('파이썬 기초', '홍길동',10000)
book1.info() 

book2 = Book('자료구조','김철수',20000)
book2.info()

book3 = Book('알고리즘','이영희',30000)
book3.info()