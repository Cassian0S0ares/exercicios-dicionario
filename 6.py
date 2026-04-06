receba = {}
listaAlfabetica = []
def analisa(receba):
    chave = list(receba.keys())
    valor = list(receba.values())
    for i in range(len(chave)):
        listaAlfabetica.append(chave[i])
    listaAlfabetica.sort()
    return listaAlfabetica
while True:
    chave = input("Digite um item: ")
    if chave == "":
        break
    valor = input("Digite algo do item: ")
    receba[chave] = {"valor" : valor}
print(analisa(receba))