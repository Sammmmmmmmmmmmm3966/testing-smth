from sympy.ntheory.factor_ import primeomega
import math

def super_factorial(x):
    lista = []
    for i in range(1,x+1):
        lista.append(math.factorial(i))
    y = math.prod(lista) # this gives us the super factorial of n
    return y
#  uses the value of the super factorial to find the super duper factorial of a number leaving us with a list and an integer
def super_duper(x):
    listb = []
    for i in range(1,x+1):
        listb.append(super_factorial(i))
    z = math.prod(listb) #this section finds the superduper factorial
    return z

print(primeomega(super_duper(6)))