produtos = []
precos = []

while True:
    produto = input("\nnome do produto (ou 'sair'):")

    if produto.lower() == "sair":
        break

    preco = float(input(f"preço de {produto}: r$ "))
    produtos.append(produto)
    precos.append(preco)
    print(f"'{produto}' adicionado!")

print("\n===== lista de compras =====")

if len(produtos) == 0:
    print("lista vazia!")
else:
    total = 0
    for i in range(len(produtos)):
        print(f"{i + 1}. {produtos[i]} - r${precos[i]:.2f}")
        total += precos[i]
