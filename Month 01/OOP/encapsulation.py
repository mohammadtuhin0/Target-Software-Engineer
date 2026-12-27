class BankAccount:
    def __init__(self):
        self.balance = 1000
        
    def _show_balance(self):
        # protected method 
        print(f"Balance: ${self.balance}")
        
    def __update_balance(self, amount):
        # private method 
        self.balance += amount
        
    def deposit(self, amount):
        if amount > 0:
            # Accessing private method internally
            self.__update_balance(amount)
            # Accessing protected method
            self._show_balance()
        else:
            print("Invalid deposit amount!")
            
account = BankAccount()
account._show_balance()
account.deposit(500)