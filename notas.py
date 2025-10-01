def leer_patron_txt(nombre_archivo):
    patron = []
    with open(nombre_archivo, "r") as f:
        for linea in f:
            fila = [int(x) for x in linea.strip().split()]
            patron.append(fila)
    return patron


notas = []
for i in range(1, 6):  
    patron = leer_patron_txt(f"nota{i}.txt")
    vector = [(-1 if n == 0 else n) for fila in patron for n in fila]
    notas.append(vector)

N = len(notas[0])
pesosFinal = [[0]*N for _ in range(N)]

for vector in notas:
    for i in range(N):
        for j in range(N):
            if i != j:
                pesosFinal[i][j] += vector[i] * vector[j]

estado = notas[0].copy()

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
