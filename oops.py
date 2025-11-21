# let us learn about the concept of oops in python
# these are the topics which are covered in oops concept
#1. CLASS AND OBJECT
#2.ENCAPSULATION
#3.ABSTRACTION
#4.INHERITANCE
#5.POLYMORPHISM
#6.METHOD OVERRIDING
#7.METHOD OVERLOADING
#8.MULTIPLE INHERITANCE

#CLASS AND OBJECT

class student:  #constructor runs when the object is created
    
    def _init_(sef,name,age):
        self.name = name        #object variable
        self.age = age
    
    
    #method = function inside class
    def display(self):
        print("name:{self,name},age={self,age}")
        
        
        
    
#ENCAPSULATION(#HID INTERNAL DETAILS,CONTROL HOW DATA IS ACCESSED)

class Bankaccount:
    def __init__(self,balance):
        self._balance = balance #private variable
        
        def deposits(self,amount):
            self._balance=+amount
            
            def get_balance(self):
                return self._balance
            
            
#ABSTRACTION(SHOW ONLY ESSENTIAL FEATURES)
from abc import ABC,abstractmethod
class car(ABC):
    def starts(self):
        pass
    
    class Tesla(car):
        def start(self):
            print("Tesla started silently")
            
            
#INHERITANCE
class Animal:
    def sound(self):
        print("Some sound")
        
class dog(Animal):
    def sound(self):
        print("Bark")
        
# these are the advanced topic of python
        