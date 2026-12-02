celsius = float(input("digite a temperatura em celsius: "))
fahrenheit = (celsius * 1.8) + 32
print(f"temperatura em fahrenheit {fahrenheit:.1f} °f\n")

fahrenheit_in = float(input("digite a temperatura em fahrenheit: "))
celsius_out = (fahrenheit_in - 32) / 1.8
print(f"temperatura em celsiu: {celsius_out:.1} °c")