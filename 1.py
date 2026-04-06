dicionario = {}

def olha(dicionario):
    maior = None
    id_maior = ""

    for id, numeros in dicionario.items():
        valor_atual = numeros["numero"]

        if maior is None or valor_atual > maior:
            maior = valor_atual
            id_maior = id

    print(f"O id do maior numero {id_maior} e o maior numero foi {maior}")

id = 0

while True:
    numero = input("Digite um número: ")

    if numero == "":
        break

    numero = int(numero)

    id += 1
    dicionario[id] = {"numero": numero}

print("Maior número é:")
olha(dicionario)