#single level
class Animal:
    def __init__(self,name):
        self.name = name 
    def makesound(self):
        return f"{self.name} makes sound"
class Cat(Animal):
    def __init__(self,name):
        super().__init__(name)
    def makesound(self):
        return f"{self.name} makes sound like meow..."
p = Animal("animal")
print(p.makesound())
o=Cat("cat")
print(o.makesound())

#multilevel
class Bird:
    def __init__(self,name):
        self.name = name
    def fly(self):
        return f"{self.name} is flying"
class Fish(Bird):
    def __init__(self,name):
        super().__init__(name)
    def swim(self):
        return f"{self.name} is swimming"
class Animal(Fish):
    def __init__(self,name):
        super().__init__(name)

p = Animal("monkey")
print(p.fly())
print(p.swim())

#hirarichal
class Rectangle():
    def __init__(self,name):
        self.name = name
    def area(self,h,w):
        return f"{self.name} of area is  {h*w} "
class Square(Rectangle):
     def __init__(self,name):
        super().__init__(name)
     def area(self,h,w):
         return f"{self.name} of area is  {3.14*h*w}"
class Circle(Rectangle):
     def __init__(self,name):
        super().__init__(name)
     def area(self,h):
         return f"{self.name} of area is  {3.14*h} "
p = Rectangle("rectangle")
print(p.area(1,2))
e=Square("square")
print(e.area(1,2))
t=Circle("circle")
print(t.area(1))

#multiple
class A:
    def greet(self):
        print("hello from a")
class B:
    def greet(self):
        print("hello from b")
class C(A,B):
    pass
c = C()
c.greet()