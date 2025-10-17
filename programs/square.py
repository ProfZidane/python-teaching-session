"""
    Écris une fonction filter_and_square qui prend une liste d’entiers et retourne une liste des carrés des nombres pairs, en utilisant une comprehension de liste. 
    Puis, écris une version avec un générateur pour traiter une liste de 1 million d’entiers sans saturer la mémoire.
"""
from typing import List

def filter_and_square(int_tab: List[int]) -> List[int]:
    return [i ** 2 for i in int_tab if i%2==0]

def filter_and_square_generator(int_tab: List[int]):
    for i in int_tab:
        if i % 2 == 0:
            yield i**2


print(filter_and_square([1,2,3,4,5]))
print(filter_and_square([]))
print(filter_and_square([5]))
print(list(filter_and_square_generator([1])))