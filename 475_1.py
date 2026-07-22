# 추상 클래스 Polygon은 추상 메소드 aera()와 perimeter()을 정의
# 자식 클래스 Rectangle의 초기화 메소드에서 사각형의 가로와 세로인 width, height 지정
# 자식 클래스 Rectangle의 메소드 area()와 perimeter()는 각각 면적과 둘레 길이를 반환
from abc import *

class Polygon(metaclass=ABCMeta):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Polygon):
    def __init__(self, width, height):
        self.width=width
        self.height=height

    def area(self):
        return self.width*self.height

    def perimeter(self):
        return (self.width+self.height)*2

rect=Rectangle(2.4,4.3)
print('사각형 면적: %.2f' %rect.area())
print('사각형 둘레: %.2f' %rect.perimeter())

