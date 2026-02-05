# This class is used to create instances and attributes needed to perform tax calculations.
class TaxCalculation:
    def __init__(self, purchaseAmount, salesRate, countyRate, totalTax, totalSales):
        # the attribute purchaseAmount holds the product's purchase amount
        self.purchaseAmount = purchaseAmount
        # this attribute holds the sales tax rate
        self.salesRate = salesRate
        # this attribute holds the county tax rate
        self.countyRate = countyRate
        # this attribute holds the total tax amount
        self.totalTax = totalTax
        # this attribute holds the total sales amount
        self.totalSales = totalSales

    # This method calculates and prints the total tax amount.
    def calculate_total_tax(self):
        self.salesRate = .2
        self.countyRate = .15
        self.totalTax = (self.purchaseAmount * self.salesRate) + (self.purchaseAmount * self.countyRate)
        print(f"The total tax amount is ${self.totalTax}.")

    # This method uses the total tax amount to calculate and print the total sales amount.
    def calculate_total_sales(self):
        # This method uses the total tax and purchase amount to calculate the total sales
        self.totalSales = self.purchaseAmount + self.totalTax
        print(f"The total sales amount is ${self.totalSales}.")

class CustomTaxCalculation(TaxCalculation):
    # This method is an example of method overriding polymorphism.
    # PART 2 -  @classmethod
    #@classmethod
    def calculate_total_tax(self):
        # This code assigns the salesRate, countyRate, and customTaxRate to specific numbers.
        self.salesRate = .2
        self.countyRate = .15
        customTaxRate = .1
        # Midterm part 2 extends this code to include additional taxes such as luxury and import tax.
        luxuryTaxRate = .1
        importTaxRate = .12
        # or let the user define the tax rates: 
        # luxuryTaxRate = float(input("Please enter the luxury tax rate."))
        # importTaxRate = float(input("Please enter the import tax rate."))
        self.totalTax = (self.purchaseAmount * self.salesRate) + (self.purchaseAmount * self.countyRate) + (self.purchaseAmount * customTaxRate) + (self.purchaseAmount * luxuryTaxRate) + (self.purchaseAmount * importTaxRate)
        print(f"The total tax amount is ${self.totalTax}.")

# create instances of the TaxCalculation class and assign the purchase amount.
purchase1 = TaxCalculation(15, 0, 0, 0, 0)
purchase2 = TaxCalculation(45, 0, 0, 0, 0)
purchase3 = TaxCalculation(80, 0, 0, 0, 0)

# run the calculate_total_tax and calculate_total_sales methods on an instance of the TaxCalculation class.
print("For Purchase 1: ")
purchase1.calculate_total_tax()
purchase1.calculate_total_sales()
print("With custom tax: ")
# run the calculate_total_tax method using an instance of the CustomTaxCalculation class.
purchase1 = CustomTaxCalculation(15, 0, 0, 0, 0)
purchase1.calculate_total_tax()

# run the calculate_total_tax and calculate_total_sales methods on an instance of the TaxCalculation class.
print("For Purchase 2: ")
purchase2.calculate_total_tax()
purchase2.calculate_total_sales()

# run the calculate_total_tax and calculate_total_sales methods on an instance of the TaxCalculation class.
print("For Purchase 3: ")
purchase3.calculate_total_tax()
purchase3.calculate_total_sales()