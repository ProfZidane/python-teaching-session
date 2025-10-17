"""
Crée une classe BankAccount avec :

Un attribut privé _balance.
Une propriété balance pour accéder/modifier le solde (avec validation : solde ≥ 0).
Une méthode __str__ pour afficher le solde.
Une méthode transfer pour transférer de l’argent vers un autre compte (gère les erreurs de solde insuffisant).
"""

class BankAccount:
    def __init__(self, balance: float = 0.0):
        self._balance = balance
    
    @property
    def balance(self):
        return self._balance
    
    @balance.setter
    def balance(self, amount: float):
        if (amount <= 0):
            raise ValueError("Value have to be greater than 0")
        self._balance = amount

    def deposit(self, amount: float):
        if (amount <= 0):
            raise ValueError("Value have to be greater than 0")
        self.balance = self.balance + amount

    def withdraw(self, amount: float):
        if (amount <= 0):
            raise ValueError("Value have to be greater than 0")
        if (self.balance - amount < 0):
            raise ValueError("Insufficient balance")
        self.balance = self.balance - amount

    def transfer(self, amount: float, to: 'BankAccount'):
        self.withdraw(amount)
        to.deposit(amount)
    
    def __str__(self):
        return "Your balance is {}".format(self.balance)
    

