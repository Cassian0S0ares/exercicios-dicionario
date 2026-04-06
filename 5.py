receba = {}
chave = []
valor = []
def analisa(receba):
    chave = list(receba.keys())
    valor = list(receba.values())
    return chave
while True:
    chave = input("Digite um item: ")
    if chave == "":
        break
    valor = input("Digite algo do item: ")
    receba[chave] = {"valor" : valor}
print(analisa(receba))