def situacao(nota):
    if nota >= 7:
        return "aprovado"
    elif nota >= 5:
        return "recuperaçao"
    else:
        return "reprovado"
    
nome = input("qual nome do aluno(a): ")
nota = float(input("qual nota: "))
print(f"o nome e: {nome} e a nota foi: {nota}")
print(situacao(nota))