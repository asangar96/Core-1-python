"""
Básico: imprime todos los números enteros del 0 al 100
"""
for a in range(101):
    print(a)

"""
Múltiples de 2: imprime todos los 
números múltiplos de 2 entre 2 y 500
"""
b = 0
while b <= 500:
    b += 2  
    print(b)

"""
Contando Vanilla Ice: imprime los números enteros del 1 al 
100. Si es divisible por 5 imprime “ice ice” en vez del número.
Si es divisible por 10, imprime “baby”
"""
x = 0
while x < 100:
    x += 1
    if x % 10 == 0:
        print("baby")
    elif x % 5 == 0:
        print("ice ice")
    else:
        print(x)

"""
Wow. Número gigante a la vista: suma los números
pares del 0 al 500,000 e imprime la suma total.
(Sorpresa, será un número gigante).
"""
y = 0
total = 0
while y <= 500000:
    total += y
    y += 2
print(total)

""" 
Regrésame al 3: imprime los números positivos comenzando 
desde 2024, en cuenta regresiva de 3 en 3.
"""
c = 2024
while c >= 2:
    c -= 3
    print(c)

"""
Contador dinámico: establece tres variables: numInicial,
numFinal y multiplo. Comenzando en numInicial y pasando por
numFinal, imprime los números enteros que sean múltiplos
de multiplo. Por ejemplo: si numInicial = 3, numFinal = 10,
y multiplo = 2, el bucle debería de imprimir 4, 6, 8, 10
(en líneas sucesivas).
"""
numinicial = 1
numfinal = 100
multiplo = 5
for n in range(numinicial, numfinal + 1):
    if n % multiplo == 0:
        print(n)