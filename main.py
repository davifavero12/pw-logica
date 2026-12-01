def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return None
    return a / b

print("===== calculadora =====")
print("1 - somar")
print("2 - sutrair")
print("3 - multiplicar")
print("4 - dividir")

opcao = input("escolha a operaçao: ")
a = float(input("digite o numero: "))
b = float(input("digite o segundo numero: "))

if opcao == "1":
    print(f"resultado: {somar(a, b)}")
elif opcao == "2":
    print(f"resultado: {subtrair(a, b)}")
elif opcao == "3":
    print(f"resultado: {multiplicar(a, b)}")
elif opcao == "4":
    resultado = dividir(a, b)
    if resultado is None:
        print("erro: divisao por zero!")
    else:
        print(f"resultado {resultado}")
else:
    print("opçao invalida!")