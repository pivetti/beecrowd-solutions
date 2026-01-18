numeros = list(map(int, input().split()))

crescente = True
decrescente = True

for i in range(len(numeros) - 1):
    if numeros[i] > numeros[i + 1]:
        crescente = False
    if numeros[i] < numeros[i + 1]:
        decrescente = False

if crescente:
    print("C")
elif decrescente:
    print("D")
else:
    print("N")

