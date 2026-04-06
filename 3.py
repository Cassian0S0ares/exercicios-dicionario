chave = ["carro", "avião", "moto"]
valor = ["Volante", "Asa", "Guidão"]
dicionario = {}
def adiciona(dicionario):
    for i in range(len(chave)):
        dicionario[chave[i]] = valor[i]
    
    print(dicionario)

adiciona(dicionario)
    

