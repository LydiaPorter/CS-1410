class TaxCalculation:
 def __init__(self, purchaseAmount):
    self.purchaseAmount = purchaseAmount

 def getPurchaseAmountFromUser(self):
   self.purchaseAmount = float(input("Enter the purchase amount: "))
   
 def calculate(self):
   salesTax = self.purchaseAmount * 0.0675
   countyTax = self.purchaseAmount * 0.04
   totalSales = self.purchaseAmount + salesTax + countyTax
   print("Your total sales amount is $", round(totalSales,2))

p1 = TaxCalculation(15)
p1.getPurchaseAmountFromUser()
p1.calculate()