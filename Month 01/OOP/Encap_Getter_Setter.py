class Employee:
    def __init__(self):
        # private att 
        self.__salary = 50000
        
    # Getter method 
    def get_salary(self):
        return self.__salary
    
    # Setter method 
    def set_salary(self, amount):
        if amount > 0:
            self.__salary = amount
        else:
            print("Invalid salary amount!")
            
emp = Employee()
# Access salary using getter
print(emp.get_salary())

# Update salary using setter
emp.set_salary(60000)
print(emp.get_salary())