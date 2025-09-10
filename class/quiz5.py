# Animal 클래스 생성
# 기능: eat()

class Animal:
    def eat(self):
        print('먹다')

# Dog 클래스 생성
# Animal 클래스 상속
# 기능: bark()

class Dog(Animal):
    def bark(self):
        print('짖다')

# a = Animal()
# a.eat()

d = Dog()
d.eat()
d.bark()


# Book 클래스 생성 - 기능: read()
# EBook 클래스 생성 - 기능: download()
# EBook 클래스에서 Book 상송받고
# EBook 이 가지고 있는 모든 기능 실행
class Book:
    def read(self):
        print('책읽기')

class EBook(Book):
    def download(self):
        print('전자책 다운로드')

# r = Book()
# r.read()

e = EBook()
e.read()
e.download()



# Monster 클래스 생성 - 기능: attack()
# slime 클래스 생성 - 기능: Jump_attack()
# Slime 클래스에서 Monster 상속받고
# Slime 이 가지고 있는 모든 기능 실행

class Monster:
    def attack(self):
        print('몬스터 기본공격')

class Slime(Monster):
    def Jump_attak(self):
        print('점프해서 몸통박치기')

# a = Monster()
# a.attack()

s = Slime()
s.attack()
s.Jump_attak()

