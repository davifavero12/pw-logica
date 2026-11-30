num1 = float(input("primeiro numero: "))
operacao = input("operaçao (+, -, *, /): ")
num2 = float(input("segundo numero: "))

match operacao:
    case "+":
        print(f"resultado: {num1 + num2}")
    case "-":
        print(f"resutado: {num1 - num2}")
    case "*":
        print(f"resultado: {num1 * num2}")
    case "/":
        if num2 != 0:
            print(f"resultado: {num1 / num2}")
        else:
            print("erro: divisao por zero!")
    case _:
        print("operaçao invalida!")
