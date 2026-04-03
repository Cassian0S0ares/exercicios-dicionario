receba = {}
def analisa():
    for nome, dados in receba.items():
        if dados["idade"] >= 18:
            print(f"Nome: {nome}")
            print(f"Idade: {dados['idade']}")
            print("-" *50)

while True:
    nome = input("Digite um nome: ")
    if nome == "":
        break
    idade = int(input("Digite a sua idade: "))
    receba[nome] = {"idade" : idade}
print("Maiores de 18:")
analisa()