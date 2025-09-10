# 학생 클래스 만들기

class Student:
    school = '연희직업학교'
    def __init__(self, id, name):
        self.student_id = id
        self.student_name = name
    def info(self):
        print(f'이름: {self.student_name} 학교: {self.school}')
# 학생 2명 만들기
# 객체 생성시 무조건 학생의 정보를 입력해야함
# 모든 학생은 '연희직업학교'를 나온 학생이다
s1 = Student(101, '둘리')
s1.info()
s2 = Student(102, '도우너')
s2.info()

Student.school = '파이썬 학교'
