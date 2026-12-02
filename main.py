def calcular_dobro(n):
    return n * 2
   
def calcular_triplo(n):
    return n * 3
def calcular_metade(n):
    return n / 2


num = float(input("digite um numero: "))

dobro = calcular_dobro(num)
triplo = calcular_triplo(num)
metade = calcular_metade(num)

print(f"\ndobro: {dobro}")
print(f"triplo: {triplo}")
print(f"\nmetade {metade}")