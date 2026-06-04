class Animal:
    def __init__(self,name):
        self.name=name
    def speak(self):
        print("I make a sound")

class Dog(Animal):
    def __init__(self, name):
        Animal.__init__(self,name)
    def speak(self):
        print("Woof woof")

class cat(Animal):
    def __init__(self, name):
        Animal.__init__(self,name)
    def speak(self):
        print("Meow")

brody = Dog("Brody")
brody.speak()
theo = cat("Theo")
theo.speak()