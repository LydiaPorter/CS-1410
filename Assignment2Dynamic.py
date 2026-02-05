# 4. Dynamic Typing: Duck or Not?
class Duck:
    def quack(self):
        print("Quack! Quack!")

class Person:
    def quack(self): 
        print("I can't quack, but I can mimic!")

def check_quack_behavior(obj):
    has_method = hasattr(obj, 'quack')
    if has_method:
        obj.quack()
    else:
        print("This object doesn't quack!")

duck = Duck()
person = Person()

check_quack_behavior(duck)
check_quack_behavior(person)