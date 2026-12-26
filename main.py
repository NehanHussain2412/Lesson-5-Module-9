class Animal:
    def eat(self):
        print("animal is eating")
class dog(Animal):
    def bark(self):
        print("dog is barking")
d=dog()
d.eat()
d.bark()