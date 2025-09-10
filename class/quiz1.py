# 도서정보를 저장하기 위한 클래스만들기
# 속성: 제목, 저자, 가격
class Book:
    def __init__(self, title, author, price):
        self.book_title = title
        self.book_author = author
        self.book_price = price
    def info(self):
        print(f'제목:{self.book_title} 저자:{self.book_author} 가격:{self.book_price}')


# book 클래스로 책 3권 만들기
b1 = Book('파이썬','이길동',12000)
b2 = Book('자료구조','미길동',12000)
b3 = Book('알고리즘','히길동',12000)

print(b1.book_title, b1.book_price)
print(b2.book_title, b2.book_price)
print(b3.book_title, b3.book_price)


# 자동차 클래스를 만들어주세요
# 속성: 모델명, 색상
class Car:
    def __init__(self, model, color):
        self.model = model # 동일한 이름 가능
        self.color = color
   
# 자동차 객체를 2대 만들고 정보를 출력하세요
c1 = Car('캐스퍼','black')
c2 = Car('k7','gold')

print(c1.model, c1.color)
print(c2.model, c2.color)


# Order 클래스를 만들어주세요
# 속성: 주문번호, 상품명, 수량
# 기능: 주문번호, 상품명, 수량 출력
# Order 클래스로 객체 2개를 만들고 출력
class Order:
    def __init__(self, order_id, product_name, quantity):
        self.order_id = order_id
        self.product_name = product_name
        self.quantity = quantity

o1 = Order(101,'노트북',3)
o2 = Order(102,'마우스',5)

print(o1.order_id, o1.product_name, o1.quantity)
print(o2.order_id, o2.product_name, o2.quantity)




