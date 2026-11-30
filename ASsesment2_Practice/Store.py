# Easy (10 Marks) Q1. Create Product class with constructor (5) • Product ID • Name
# Q2. Create object and display details (5) Moderate (15 Marks) 
# Q3. Implement Getter and Setter for Price (5) 
# Q4. Create a TaxCalculator helper class with method get_tax(price) 
# returning 5% tax; inside Product, create a TaxCalculator object in 
# constructor (Composition) and delegate tax calculation in a method final_price()
# that adds 5% tax after subtracting 10% discount if price >= 1000 (5)
# Q5. Create Store container class to store multiple products and display all products (5)

class TaxCalculator :
    def get_tax(self,price):
        return price + 0.05
    
class Product:
    def __init__(self,product_id,name):
        self.product_id = product_id
        self.name =name
        self.__price = 0
        self.tax = TaxCalculator()
                
    def display(self):
        print("PRoduct ID :" ,self.product_id)
        print("PRoduct NAme :" ,self.name)
        print("Price : ", self.__price)
        tax = self.tax.get_tax(self.__price)
        print(self.name, "Tax is :",tax)
        
    def final_price(self):
        if self.__price >= 1000:
            discounted = self.__price - (self.__price * 0.10)
        else:
            discounted = self.__price

        tax_amount = self.tax.get_tax(discounted)   # Delegation
        return discounted + tax_amount
        
    def get_price(self):
        return self.__price
    
    def set_price(self,value):
        if value > 0:
            self.__price = value
        else:
            print("Invalid prixe")
            
class Store:
    def __init__(self,store_name):
        self.store_name = store_name
        self.product = []
        
    def add_products(self,product):
        self.product.append(product)
        
    def show(self):
        print("---------------------")
        print("\n store ",self.store_name)
        for p in self.product:
            p.display()
            print("-----------------------")
            
s = Store("Tech MArt")

for i in range(2):
    product_id = int(input("Enter Product ID: "))
    name = input("Enter Name: ")
    price = float(input("Enter Price: "))

    p = Product(product_id, name)
    p.set_price(price)
    s.add_products(p)

s.show()
             
# product_id = int(input("Enter pid : "))
# name = input("Enter name : ") 
# price = int(input("price : "))
# p = Product(product_id,name)
# p.set_price(price)
# p.display()