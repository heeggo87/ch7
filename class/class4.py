# 상속

# 부모 클래스
class Person:
    def eat(self):
        print('밥을 먹는다')
    def sleep(self):
        print('잠을 잔다')

# 자식 클래스 
class Student(Person):
    def study():
        print('공부를 한다')

# 또다른 자식 클래스 
class Teacher(Person):
    def teach():
        print('가르친다')


s = Student()
s.eat()
s.sleep()
s.study()



