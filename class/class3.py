# 생성자

class Student:
    # __init__ : 객체가 생성될 때 자동으로 호출되는 생성자
    def __init__(self, id, name, grade):
        self.stu_id = id
        self.stu_name = name
        self.stu_grade = grade

    def info(self):
        print(f'학번:{self.stu_id} 이름:{self.stu_name}')


# 클래스로 객체 생성
# 객체를 생성할때 데이터가 없으면 생성이 안됨
# 데이터를 강제로 입력시킬때 생성자를 사용
# 첫번째 학생 만들기
stu1 = Student(101,'둘리',2)
stu1.info() # 학번:101 이름:둘리

# 두번째 학생 만들기
stu2 = Student(102,'도우너',2)
# 데이터를 각각 출력
print(stu2.stu_id)
print(stu2.stu_name)
print(stu2.stu_grade)