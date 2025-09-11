# raise: 에러를 강제로 발생시키는 명령

# 오류 회피하기
# 오류가 발생해도 pass를 사용해서 통과시키기
f = None
f = open("test.txt", 'w')

try:
    f = open("test.txt", 'r')
except FileNotFoundError as e:
    print(e)
finally:
    if f == None:
        print('파일이 없습니다')
    else:
        print('파일을 닫았습니다')
        f.close()

# # 오류 일부러 발생시키기
# class Bird:
#     def fly(self):
#         raise NotImplementedError
    
# class Eagle(Bird):
#     pass

# eagle = Eagle()
# eagle.fly()

# 오류를 해결하기 위해 반드시 fly 함수를 구현해야 한다
# 자식 클래스에서 함수를 재정의하는 것을 유도할때 사용한다
class Bird:
    def fly(self):
        raise NotImplementedError
    
class Eagle(Bird):
    def fly(self):
        print("fly~~~")  

eagle = Eagle()
eagle.fly()

