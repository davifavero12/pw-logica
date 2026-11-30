perguntas = [
    "capital do brasil",
    "capital da argentina",
    "capital do japao",
    "capital da frança",
    "capital da alemanha",
]

respostas = ["brasilia", "buenos aires","toqui", "paris", "berlim" ] 

certou = 0

print("===== quiz de capitais =====")

for i in range(len(perguntas)):
    respostas = input(f"{i + 1}. {perguntas[i]}?")

    if respostas.lower().strip() == respostas[i]:
        print("correto!")
        acertos += 1
    else:
        print(f"errado! era {respostas[i].title()}")

print(f"\nvoce acertou {acertos} de {len(perguntas)}")
nota = acertos / len(perguntas) * 10
print(f"nota {nota:.1f}")

if nota >= 7:
    print("aprovado")
elif nota >= 5:
    print("recuperaçao")
else:
    print("reprovado")