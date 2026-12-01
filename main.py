notas = {
    "ana": 8.5,
    "bruno": 6.0,
    "carla": 9.2,
}

print(f"nota da ana: {notas['ana']}")

for nome, nota in notas.items():
    print(f"{nome} tirou {nota}")