import random

senha = random.randint(1, 20)
tentativas = 0

print("pensei num munero de 1 a 20. tente adivinhar!")

while True:
    palpite = int(input("\nseu palpite: "))
    tentativas += 1

    if palpite == senha:
        print(f"acertou em {tentativas} tentativas!")
        break
    elif palpite < senha:
        print("muito baixo! tenta um numero maior!")
    else:
        print("muito alto! tenta um numero menor!")

if tentativas <= 3:
    print("excelante, voce e muito bom!")
elif tentativas <= 6:
    print("nada mal!")
else:
    print("foi dificil hein!")