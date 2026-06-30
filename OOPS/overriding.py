'''
#Method Overriding?
Redefining aq parent class method
inside the child class

- same method name
- same parameters

child class method changes the
behaviour of parent class method

speak()
'''
'''
class Animal:
    def sound(self):
        print("Animal Makes sound")
class Dog(Animal):
    def sound(self):
        print("Dog Barks")
d1 = Dog()
d1.sound()
'''

'''
dog object calls sound()
         |
python will search inside the dog
         |
    method found
         |
    Parent ignored

#important rule:method name should be same

Super():   super function
accessing parent class method
'''

'''
class Parent:
    def show(self):
        print("Parent Method")
class Child(Parent):
    def show(self):
        #call the parent method
        super().show()
        print("Child Method")
c1 = Child()
c1.show()

  

class Child(Parent):
    def show(self):
        print("Parent Method")
class GrandChild(Parent):
    def show(self):
        #call the parent method
        super().show()
        print("GrandChild Method")
c1 = GrandChild()
c1.show()
'''

'''
#Is it possible to override the constructor?

class Parent:
    def __init__(self):
        print("Parent constructor")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child Constructor")

c1 = Child()
'''
'''
class Parent:
    def __init__(self,name):
        self.name = name
        print("Parent constructor")

class Child(Parent):
    def __init__(self,name):
        super().__init__(name)
        #print(self.name)
        print("Child Constructor")

c1 = Child("MANISH")
print(c1.name)
'''

'''
MRO: Method Resolution Order
order in which python searches
methods

class A:
    def show(self):
        print("class A")
class B(A):
    pass
class C(A):
    pass
class D(B,C):
    pass
d1 = C()
d1.show()
#Prints order
print(D.mro())
'''