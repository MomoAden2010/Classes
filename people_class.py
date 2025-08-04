class Person:
    def __init__(self, age, height, name, weight):
        self.age = age
        self.height = height
        self.name = name
        self.weight = weight
    
    def information_display(self):
        print("Personal information - Your age is {}, Your height is {}, Your name is {} and Your weight is {}".format(self.age,self.height,self.name,self.weight))

person1 = Person("14","163cm","Momoore","44kg")
person1.information_display()

person2 = Person("18","161cm","Leena","60kg")
person2.information_display()
