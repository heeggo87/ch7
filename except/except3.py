# 여러 개의 오류 처리하기
# 발생하는 오류에 따라 except 블록을 찾아간다
# try:
#     lis = [1,2,3] # 오류 여러개 작성하기
#     lis[3]
#     4/0
# except IndexError as e:
#     print('인덱스 에러 발생')
# except ZeroDivisionError as e:
#     print('나누기 에러 발생')
    

# except 블록 하나로 에러 여러개 처리하기
try:
    lis = [1,2,3]
    lis[3]
    4/0
except (IndexError, ZeroDivisionError) as e:
    print(e)
