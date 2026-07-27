class Animal:
    species = "Animal"
    counter = 0

    def __init__(self, name, sound):
        self.name = name
        self.sound = sound
        self.__age = 0
        Animal.counter += 1

    def speak(self):
        print(self.name, "says", self.sound)

    def set_age(self, age):
        self.__age = age

    def get_age(self):
        return self.__age


class Dog(Animal):

    def speak(self):
        print(self.name, "barks:", self.sound)


animal1 = Animal("Cat", "Meow")
animal2 = Animal("Cow", "Moo")
dog1 = Dog("Max", "Woof")

animal1.speak()
animal2.speak()
dog1.speak()

dog1.set_age(5)
print("Dog Age:", dog1.get_age())

print("Total Animals Created:", Animal.counter)
        