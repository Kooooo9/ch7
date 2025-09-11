# # math 모듈 가져오기
# import math

# # math 모듈의 ceil과 floor 함수 사용하기
# # ceil: 올림
# # floor: 내림
# print(math.ceil(3.14))
# print(math.floor(3.14))

# from math import ceil, floor
# ceil(3.14)
# floor(3.14)

# # random 모듈을 가져와서
# # randint(시작, 끝) 함수로
# # 1~6 사이의 랜덤 숫자 6개를 뽑아보세요
# from random import randint
# for _ in range(6):
#     print(randint(1,6))

# # time 모듈을 가져와서
# # sleep(초) 함수로
# # 2초 동안 기다린 뒤 '끝'을 출력
# from time import sleep
# sleep(2)
# print('끝')

# # os 모듈을 가져와서
# # getcwd() 함수로
# # 현재 작업 경로를 출력
# from os import getcwd
# getcwd()

# # 파이썬을 개발하다가 자주 만나는 에러

# lis = [1,2,3]

# # 리스트에서 요소 꺼내기
# # 위 리스트의 인덱스 범위: 0~2
# lis[3]

# 파일 열기
# 존재하지 않는 파일을 열면 에러남
# # 'w' 쓰기모드는 상관없음
# f = open('a.txt', 'r')

# 나누는 값이 0이면 에러남
# print(4 / 0)

# # 위에서 오류가 나면 프로그램이 중간에 종료됨
# print('프로그램이 정상적으로 종료되었습니다')

# # 예외 처리: 오류가 발생해도 프로그램이 멈추지 않고
# # 계속 실행할 수 있도록 처리하는 것

# try 블록 안에서 오류가 발생하면 except 블록이 실행됨
# 오류가 발생하지 않으면 except 블록 실행 안됨
# # 예외 처리 구조
# try:
#     # 에러가 발생할 수 있는 코드
#     4 / 0
# # 에러 타입이 맞지 않으면 예외처리 안됨
# # 실제로 발생되는 에러의 종류 as 변수
# except IndexError as e: 
#     # 에러가 났을 때 처리할 코드
#     print(e)
# print('프로그램이 정상적으로 종료 되었습니다')

# try - finally 구조
# finally는 오류와 상관없이 항상 실행됨

# 오류 여러개 처리하기
# 발생하는 오류에 따라 except 블록을 찾아간다
# try:
#     lis = [1,2,3]
#     lis[3]
#     # 4/0
# except (IndexError, ZeroDivisionError) as e:
#     print(e)

# # try-except-else 구조
# try:
#     # 사람의 나이 입력받기
#     age = int(input())
# except ValueError as e:
#     print('사람의 나이가 정확하지 않습니다')
# else:
#     if age <= 18:
#         print('입장 불가')
#     else:
#         print('입장 가능')

# class Bird:
#     def fly(self):
#         raise NotImplementedError 

# # Bird를 상속받는 자식 클래스 만들기
# class Eagle(Bird):
#     def fly(self):
#         print('fly')
# eagle = Eagle()
# eagle.fly()

# print(len('python'))
# print(len([1,2,3]))
# print(len((1,'a')))

# print(max([1,5,3,4]))
# print(min([1,5,3,4]))

# print(round(4.6))
# print(round(4.2))
# print(round(5.578, 2))

# print(sorted([3,1,2]))
# print(sorted(['a','c','b']))

# print(list(reversed([3,1,2])))
# print(sum([1,2,3]))

# type: 자료형 확인
# print(type(123))
# print(type('abc'))
# print(type([1,2,3]))

# print(abs(-3))
# print(abs(-1.2))

# for i, value in enumerate(['a','b','c']):
#     print(i, value)
# t1 = ('a','b','c')
# t2 = ('c','d','e')
# print(list(zip(t1, t2)))

# from datetime import datetime, date, time
# dt = datetime(2025,9,11,12,38,00)

# print(dt.date())
# print(dt.time())

# date_str = '20250911'
# print(datetime.strftime(date_str, '%Y%m%d'))

f = None
try:
    f = open('text.txt', 'r')
except FileNotFoundError as e:
    print(e)
finally:
    if f == None:
        print('파일이 없습니다')
    else:
        print('파일을 닫았습니다')
        f.close()


























