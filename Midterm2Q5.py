class Duck():
    def quack(self):
        print("Quack! Quack!")
class Person():
    def quack(self):
        print("I can't quack, but I can mimic!")

def check_quack_behavior(obj):
    can_quack = hasattr(obj, 'quack')
    if can_quack == True:
       obj.quack()
    else:
       print("This object doesn't quack!")

duck1 = Duck()
duck2 = Duck()
person1 = Person()
person2 = Person()

check_quack_behavior(duck1)
check_quack_behavior(duck2)
check_quack_behavior(person1)
check_quack_behavior(person2)