"""
Hacer una función recursiva en Python que pedirá
una lista, una posición inicial PI y una posición
final PF y retornará la suma de los números
entre esas posiciones.
"""


def suma_posiciones(lst, pi, pf):

    # Caso base
    if pi > pf:
        return 0

    return lst[pi] + suma_posiciones(lst, pi + 1, pf)


n = int(input("Ingrese tamaño de la lista: "))

lst = []

for i in range(n):
    num = int(input(f"Ingrese número {i+1}: "))
    lst.append(num)

pi = int(input("Ingrese posición inicial: "))
pf = int(input("Ingrese posición final: "))

resul = suma_posiciones(lst, pi - 1, pf - 1)

print("Lista:", lst)
print("Resultado:", resul)