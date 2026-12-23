""" Ung dung nguyen ly ke thua trong OOP cho bai tap ve dong vat """
# 1 lop co the ke thua cac thuoc tinh va phuong thuc cua lop khac. Lop ke thua duoc goi la lop con, lop duoc ke thua duoc goi la lop cha. 
# Lop con co the ke thua nhieu lop cha (da ke thua) va lop cha co the co nhieu lop con (da ke thua)

# Xay dung class "cha" (base class)
class Animal:

    #Constructor: xay dung ra doi tuong 
    def __init__(self, animalType, name, breed, age, color, width, height, weight):
        self.animalType = animalType
        self.name = name
        self.breed = breed
        self.age = age
        self.color = color
        self.width = width
        self.height = height
        self.weight = weight

    # Phuong thuc
    # Phat ra am thanh:
    def makeSound(self):
        print("Unknown sound")
    # In thong tin 
    def printMe(self):
        print(f"animalType: {self.animalType}, name: {self.name}, breed: {self.breed}, age: {self.age}, color: {self.color}, width: {self.width}, height: {self.height}, weight: {self.weight}")

a1 = Animal("Human", "John", "Caucasian", "30", "White", "", "180cm", "70kg")
a1.printMe()

class Dog(Animal):

    #Constructor cua lop con
    def __init__(self, name, breed, age, color, width, height, weight, isTrained):
        # Goi constructor cua lop cha
        Animal.__init__(self, "Dog", name, breed, age, color, width, height, weight)
        # Gan gia tri cho cac thuoc tinh bo sung
        self.isTrained = isTrained

    # Override phuong thuc makeSound cua lop cha
    def makeSound(self):
        print(f"{self.name} says: Woof Woof")            

    def kt_isTrained(self):
        if self.isTrained:
            print(f"{self.name} is trained.")
        else:
            print(f"{self.name} is not trained.") 

dog1 = Dog("Buddy", "Golden Retriever", "3", "Golden", "", "60cm", "30kg", True)
dog2 = Dog("Max", "German Shepherd", "5", "Black and Tan", "", "65cm", "35kg", False)
dog1.makeSound()
dog1.printMe()
dog2.makeSound()
dog2.printMe()
dog1.kt_isTrained()
dog2.kt_isTrained()

class Cat(Animal):
    def __init__(self, name, breed, age, color, width, height, weight, isIndoor):
        # Goi constructor cua lop cha
        Animal.__init__(self, "Cat", name, breed, age, color, width, height, weight)
        # Gan gia tri cho cac thuoc tinh bo sung
        self.isIndoor = isIndoor

    # Override phuong thuc makeSound cua lop cha
    def makeSound(self):
        print(f"{self.name} says: Meow Meow") 
    def kt_isIndoor(self):
        if self.isIndoor:
            print(f"{self.name} is an indoor cat.")
        else:
            print(f"{self.name} is an outdoor cat.")       

cat1 = Cat("Whiskers", "Siamese", "2", "Cream", "", "25cm", "5kg", True)
cat2 = Cat("Mimi", "Persian", "4", "White", "", "30cm", "6kg", False)

cat1.printMe()
cat1.makeSound()
cat1.kt_isIndoor()

cat2.printMe()
cat2.makeSound()
cat2.kt_isIndoor()





