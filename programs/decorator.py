"""
Écris un décorateur log_time qui mesure et affiche le temps d’exécution d’une fonction. 
Applique-le à une fonction compute_factorial qui calcule la factorielle d’un nombre.
"""
import datetime

def log_time(func):
    def wrapper(*args, **kwargs):
        print("Starting the function execution...")
        start_time = datetime.datetime.now()
        result = func(*args, **kwargs)
        end_time = datetime.datetime.now()
        duration = end_time - start_time
        print("Execution time: {}".format(duration))
        return result
    return wrapper

@log_time
def compute_factorial(n):
    if n == 0:
        return 1
    else:
        return n * compute_factorial(n-1)