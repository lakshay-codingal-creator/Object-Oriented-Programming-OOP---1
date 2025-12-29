class Parrot:
    def __init__(self,color,name,age):
        self.color = color
        self.name = name
        self.age = age
    
    def display(self):
        print("The color of this parrot is",self.color)
        print("The name of this parrot is",self.name)
        print("The age of this parrot is",self.age)

p1 = Parrot("green","mike",20)
p1.display()
p2 = Parrot("red","miku",13)
p2.display()
        