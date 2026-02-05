# 3. Animal Sounds (using Method Overriding)
class Animal:
    def make_sound(self, sound):
        print(sound)

class Dog(Animal):
    def make_sound(self):
        print("Woof!")

class Cat(Animal):
    def make_sound(self):
        print("Meow!")

class Duck(Animal):
    def make_sound(self):
        print("Quack!")

def make_animal_sound(animal):
   animal.make_sound()
        
dog = Dog()
cat = Cat()
duck = Duck()
make_animal_sound(dog)
make_animal_sound(cat)
make_animal_sound(duck)