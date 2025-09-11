# # 수학 함수 math 모듈 가져오기
# import math

# # math 모듈의 ceil 과 floor 함수 사용하기
# # ceil: 무조건 올림
# # floor: 무조건 내림

# print(math.ceil(3.14)) # 4
# print(math.floor(3.14)) # 3

# 모듈에서 함수만 가져오기
from math import *

# 함수 이름 그대로 사용 가능
ceil(3.14)
floor(3.14)


# random 모듈을 가져와서 randint(시작, 끝) 함수로
# 1~6 사이의 랜덤 숫자 6개를 뽑아보세요
# import random
from random import randint

for _ in range(6): # 반복문 range
    print(randint(1, 6))


# time 모듈을 가져와서 sleep(초) 함수로 
# # 2초 동안 기다린 뒤 "끝!"을 출력하세요
from time import sleep

sleep(2)
print('끝!')


# os 모듈을 가져와서 getcwd() 함수로
# 현재 작업 경로를 출력하세요
from os import getcwd

print('현재 작업 경로:', getcwd())
