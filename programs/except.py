"""
    Écris une fonction safe_divide qui divise deux nombres et gère les erreurs de division par zéro et de type incorrect (ex : passage d’une chaîne). 
    Utilise une exception personnalisée InvalidInputError pour les types invalides.
"""

class InvalidInputError(Exception):
    pass

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        raise ValueError("Error: Division by zero is not allowed.")
    except TypeError:
        raise InvalidInputError("Error: Invalid input type.")

try:
    print(safe_divide(1,1))
    print(safe_divide(4,2))
    print(safe_divide(1,0))
except ValueError as ve:
    print(ve)
except InvalidInputError as ie:
    print(ie)
