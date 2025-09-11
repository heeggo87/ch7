# 예외 처리 구조
# try 블록 안에서 오류가 발생하면 except 블록이 실행됨
# 오류가 발생하지 않으면 except 블록 실행 안됨
try:
    4/0 # 에러가 발생할 수 있는 코드
except ZeroDivisionError as e: # 발생오류 as 오류변수
    print(e)

# 확인용 코드
print('프로그램이 정상적으로 종료되었습니다')




