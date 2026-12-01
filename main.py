agenda = {}

agenda["ana"] = "51 99999-11111"
agenda["bruno"] = "51 98888-2222"
agenda["carla"] = "51 97777-3333"

print("telefone de ana: ", agenda["ana"])
print("telefone de diego: ", agenda.get("diego", "nao cadastrado"))

agenda["bruno"] = "51 96666-4444"

del agenda["carla"]

print("\n===== agenda =====")
for nome, telefone in agenda.items():
    print(f"{nome}: {telefone}")

    print(f"\ntotal de contados: {len(agenda)}")

if "ana" in agenda:
    print("ana esta na agenda.")