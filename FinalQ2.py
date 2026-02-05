# Question 2
class Bank:
    def __init__(self, balance, new_amount):
        self.balance = balance
        self.new_amount = new_amount

    def add(self):
        self.balance = self.balance + self.new_amount
        print(f"Your updated balance after adding ${self.new_amount} is ${self.balance}.")

    def remove(self):
        self.balance = self.balance - self.new_amount
        print(f"Your updated balance after removing ${self.new_amount} is ${self.balance}.") 

bank1 = Bank(1000, 500)
bank1.add()
bank1.remove()