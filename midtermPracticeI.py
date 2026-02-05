# Class Creation
class DiscountCalculator:
    def __init__(self, ogPrice, discountRate, discountAmount, finalPrice):
        # create attributes
        self.ogPrice = ogPrice
        self.discountRate = discountRate
        self.discountAmount = discountAmount
        self.finalPrice = finalPrice
    def calculate_discount_amount(self):
        self.discountAmount = self.ogPrice * self.discountRate
        print(f"The discount amount is ${self.discountAmount}.")
    def getFinalPrice(self):
        self.finalPrice = self.ogPrice - self.discountAmount
        print(f"The final price is ${self.finalPrice}.")

# Inheritance
class BulkDiscountCalculator(DiscountCalculator):
    def calculate_discount_amount(self):
        bulkDiscountRate = .4
        if self.ogPrice >= 50:
            self.finalPrice = self.ogPrice - (self.ogPrice * self.discountRate)
            self.finalPrice = self.finalPrice - (self.finalPrice * bulkDiscountRate)
            print(f"The final price (after bulk discount) is ${self.finalPrice}.")

# create instances. __init__
price1 = DiscountCalculator(10, .2, 0, 0)
price2 = DiscountCalculator(75, .2, 0, 0)
price3 = BulkDiscountCalculator(100, .2, 0, 0)

price1.calculate_discount_amount()
price1.getFinalPrice()
price2.calculate_discount_amount()
price2.getFinalPrice()

price3.calculate_discount_amount()