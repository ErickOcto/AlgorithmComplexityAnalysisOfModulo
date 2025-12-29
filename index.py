import time
import matplotlib.pyplot as plt
import sys

sys.setrecursionlimit(20000)

def modulo_repetitif(a, b):
    if b == 0:
        return "Error: Division by zero not allowd"
    while a >= b:
        a = a - b
    return a


def modulo_rekursif(a, b):
    if b == 0:
        return "Error: Division by zero not allowd"
    if a < b:
        return a
    return modulo_rekursif(a - b, b)


input_sizes = [i for i in range(1, 10251, 250)]
time_iteratif = []
time_rekursif = []

for n in input_sizes:
    start_time = time.time()
    modulo_repetitif(n, 1)
    time_iteratif.append(time.time() - start_time)
    start_time = time.time()
    modulo_rekursif(n, 1)
    time_rekursif.append(time.time() - start_time)

plt.figure(figsize=(10, 6))
plt.plot(input_sizes, time_iteratif, label='Iterative (While Loop)', marker='o')
plt.plot(input_sizes, time_rekursif, label='Recursive', marker='o')

plt.title('Comparsion Running Time: Modulo Manual')
plt.xlabel('Input Size')
plt.ylabel('Execution Time (Second)')
plt.legend()
plt.grid(True)
plt.show()
