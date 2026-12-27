class Calculator:
    def add(self, *numbers):
        return sum(numbers)
    
calc = Calculator()
print(calc.add(5))
print(calc.add(3, 10))
print(calc.add(4, 6, 10))