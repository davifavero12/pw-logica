num1 = float(input("digite o num1: "))
num2 = float(input("digite o num2: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
print(f"\nsoma: {soma}")
print(f"\nsubtraçao: {subtracao}")
print(f"\nmultiplicaçao: {multiplicacao}")

if num2 != 0:
    divisao = num1 / num2
    print(f"divisao: {divisao}")
else:
    print("divisao: nao e possivel dividir por zero.")