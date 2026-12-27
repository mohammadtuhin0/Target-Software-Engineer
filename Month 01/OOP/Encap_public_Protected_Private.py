
# Public
class Employee:
    def __init__(self, name):
        self.name = name
    
    # public method 
    def display_name(self):
        print(self.name)
        
emp = Employee("Tuhin")
emp.display_name()
# print(emp.name)


# Protected
class Employee:
    def __init__(self, name, age):
        # public
        self.name = name    
        # protected
        self._age = age        

class SubEmployee(Employee):
    def show_age(self):
        # Accessible in subclass
        print("Age:", self._age)   

emp = SubEmployee("Ross", 30)
# Public accessible
print(emp.name) 
# Protected accessed through subclass
emp.show_age()


# Private members
class Members:
    def __init__(self, name, salary):
        # public
        self.name = name
        # private
        self.__salary = salary
        
    def show_salary(self):
        print("Salary:", self.__salary)
        
mbr = Members("Roboters", 30000)
print(mbr.name)
mbr.show_salary()