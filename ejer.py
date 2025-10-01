patronA = [[1, 1], [1, 0]]
patronB = [[0, 0], [0, 1]]

vectorA = [(-1 if n == 0 else n) for fila in patronA for n in fila]
vectorB = [(-1 if n == 0 else n) for fila in patronB for n in fila]


pesosA = [[] for _ in range(len(vectorA))]
pesosB = [[] for _ in range(len(vectorB))]
pesosFinal = [[] for _ in range(len(vectorA))]


for i in range(len(vectorA)):
    for j in range(len(vectorA)):
        pesosA[i].append(vectorA[i] * vectorA[j])


for i in range(len(vectorB)):
    for j in range(len(vectorB)):
        pesosB[i].append(vectorB[i] * vectorB[j])


for i in range(len(vectorB)):
    for j in range(len(vectorB)):
        if i != j:
            pesosFinal[i].append(pesosA[i][j] + pesosB[i][j])
        else:
            pesosFinal[i].append(0)


estado = [1, 1, 1, -1]

#checar aca 
def actualizar_estado(vec, matriz):
    nuevo = []
    for i in range(len(vec)):
        acumulado = 0
        for j in range(len(matriz[0])):
            acumulado += matriz[i][j] * vec[j]
        nuevo.append(1 if acumulado >= 0 else -1)
    return nuevo


previo = [0] * len(estado)
while estado != previo:
    previo = estado.copy()
    estado = actualizar_estado(estado, pesosFinal)
    print(estado)
