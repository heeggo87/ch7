# try-except-else 구조
# 오류가 발생하면 exept, 오류가 발생하지 않으면 else가 실행된다

# 술집에 온 사람의 나이를 확인하고 입장 여부를 판단하는 코드
try:
    age = int(input('나이를 입력하세요: '))
except ValueError as e:
    print('사람의 나이가 정확하지 않습니다')
else:
    if age <= 18:
        print('입장 불가')
    else:
        print('입장 가능')

# 잘못된 값이 들어오면 형변환 불가
age = int(input())

