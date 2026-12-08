"""
====================================================================
Smart Hospital Management System (50 Marks)
====================================================================

Easy (10 Marks)
Q1. Create Patient class with constructor (5)
    - Patient ID • Name
Q2. Create object using user input and display details (5)

Moderate (25 Marks)
Q3. Implement Getter and Setter for Bill Amount (5)
Q4. Calculate Final Bill using methods (15% discount) (5)
Q5. Create Ward container class to store multiple patients AND
    delegate discount calculation to BillingHelper (5)
Q6. Handle invalid bill amounts using Exception Handling &
    Custom Exception InvalidBillError (5)
Q7. Use datetime module to store admit date, random module for ID,
    and @classmethod to update hospital name (5)

Difficult (15 Marks)
Q8. Create billing.py module and import it (5)
Q9. Implement Patient and EmergencyPatient inheritance, override
    bill calculation method, and overload '+' operator to add two
    patients' bills (5)
Q10. Create async method verify_insurance() with asyncio.gather() AND
     create thread for discharge report using sleep() and join() (5)

How to work on this question:
1. main.py is the file that runs.
2. Create billing.py as your extra module file.
3. Use billing.py from main.py, for example: import billing
4. Open main.py and run it.
====================================================================
"""
from datetime import date
import random
import asyncio
import threading
import time
# Write your program below:
class Invalidamt(Exception) :
        pass
    
class Billingelper:
    def get_disc(self,amt):
        return amt * 0.10
        

class Patient:
    hospital_name = "City hospital"
    def __init__(self,patient_id,name,admit_dt):
        self.patient_id = patient_id
        self.name = name
        self.__bill_amt = 0
        self.helper = Billingelper()
        self.admit_dt = admit_dt     
    def get_billamt(self):
        return self.__bill_amt;
    
    def set_billamt(self, cost):
        if cost <= 0:
            raise Invalidamt("Enter amount greater than zero!")
        self.__bill_amt = cost
        
   
        
    def display(self):
        print("------------------")
        
        print("Patien id :" , self.patient_id)
        print("Patient name : ",self.name)
        print("Bill Amount : ",self.__bill_amt)
        print("Final Price :",self.final_bill())
        print("Date : ",self.admit_dt)
        print("hospital name: ",Patient.hospital_name)
        
    def final_bill(self):
        disc = self.helper.get_disc(self.__bill_amt)
        return self.__bill_amt - disc
    
    @classmethod
    def change_hospital(cls,new_name):
        cls.hospital_name = new_name
        
    def __add__(self,other):
        return self.__bill_amt + other.__bill_amt
    
    async def verify_insurance(self):
        print("Verifying insurance :",self.name)
        await asyncio.sleep(3)
        print("insurance verified : ", self.name)
        
    
        
    
    
class EmergencyPatient(Patient):
    def __init__(self, patient_id, name, admit_dt,icu_charge):
        super().__init__(patient_id, name, admit_dt)
        self.icu_charge = icu_charge
        
    def final_bill(self):
        return super().final_bill() + self.icu_charge
    
    def display(self):
        super().display()
        print("Icu chrg :", self.icu_charge)
        
    
class Ward:
    def __init__(self,ward_name):
        self.ward_name = ward_name
        self.pat = []
        
    def add_pat(self,p):
        self.pat.append(p)
        
    def display(self):
        print("ward name : ",self.ward_name,"=====")
        for p in self.pat:
            p.display()
            
   
def discharge_report(patient):
        print("generating discharge report")
        time.sleep(3)
        print("Discharge report generated!!!",patient.name)        
        
w = Ward("General")
try:  
    new_hosp = input("Enter Hospital Name: ")
    Patient.change_hospital(new_hosp)
    n = int(input("How many patient :"))
    for i in range(n):
        # pid = int(input("Enter pid : ")) first told to enter then told to generate
        pid = random.randint(1,1000)
        pname = input("Pname :")
        amt = float(input("Enter Bill :",))

        p = Patient(pid,pname,date.today())
        p.set_billamt(amt)
        w.add_pat(p)
        
        ep = EmergencyPatient(random.randint(1, 1000), "Riya", date.today(),2000)
        ep.set_billamt(5000)
        w.add_pat(ep)
        
        t = threading.Thread(target=discharge_report, args=(p,))
        t.start()
        t.join()
            
        async def run_insurance(p1, p2):
            await asyncio.gather(
                    p1.verify_insurance(),
                    p2.verify_insurance()
    )

        print("Total Bill (Regular + Emergency):", p + ep)
except Invalidamt as e:
    print("Custom msg : ",e)
except ValueError:
    print("Enter valid num")
w.display()
asyncio.run(run_insurance(p, ep))
        