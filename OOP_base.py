""" Lap trinh huong doi tuong (OOP) co ban """
# 1 doi tuong (class) co the co nhieu thuoc tinh (properties) va nhieu phuong thuc (methods)
# Thuong dung so do UML de mo hinh hoa, gom 3 phan: ten class, properties (- : private, + : public, # : protected), methods (functions)
 
# Dinh nghia class don gian 
class SimpleClass: # Clas la ban thiet ke de tao ra cac object (instance)
    # Class attribute -> chia se chung cho tat ca cac instance cua class
    i = 5 

    # _init_
    # Constructor gom attribute cua instance (object) 
    def __init__(self): 
        # Attribute of an instance of class
        self.j = 7

    # methods
    def printMe(self):
        print(self.j)

# Tao ra cac instance cua class
objectA = SimpleClass()
objectB = SimpleClass()    

objectA.printMe() # 7
print(objectB.i)

# Thay doi gia tri cua thuoc tinh
objectA.i = 100
objectB.j = 500
print(objectA.i) # 100
objectB.printMe() # 500
print(objectB.i) # 5

# Static method: Su dung phuong thuc khong can tao ra instance cua class
# Su dung danh dau @staticmethod de khai bao static method
# Static method khong the truy cap vao cac thuoc tinh cua instance (self) hay class (cls), ma phai truyen tham so vao static method
class SimpleClass2:

    # Constructor
    def __init__(self):
        self.name = "Trung"

    # Methods
    def hello(self):
        print("Hello", self.name)

    # Static methods
    @staticmethod
    def hi(name):
        print("Hi", name)

objectC = SimpleClass2()
objectD = SimpleClass2()

objectC.hello()
objectC.hi("Peter")

SimpleClass2.hi("John") # Goi static method ma khong can tao instance cua class