tarefas = []
feitas = []

while True:
    print("\n===== minhas terefas =====")
    print("1 - adicionar tarefa")
    print("2 - ver tarefas")
    print("3 - concluir tarefa")
    print("4 - remover tarefa")
    print("5 - sair")
    opcao = input("escolha: ")

    if opcao == "1":
        tarefa = input("nova tarefa: ")
        tarefas.append(tarefa)
        feitas.append(False)
        print(f"' {tarefa}' adicionada!")
    elif opcao == "2":
        if len(tarefas) == 0:
            print("nenhuma tarefa.")
        else:
            for i in range(len(tarefas)):
                status = "[x]" if feitas[i] else "[]"
                print(f"{i + 1}. {status} {tarefas[i]}")
            total = len(tarefas)
            concluidas = feitas.count(True)
            print(f"\n{concluidas}/{total} concluidas")
    elif opcao == "3":
        num = int(input("numero da tarefa: "))
        if num >= 1 and num <= len(tarefas):
            feitas[num - 1] = True
            print(f"'{tarefas[num - 1]}' concluida!")
        else:
            print("numero invalida!")
    elif opcao == "4":
        num = int(input("numero da tarefa: "))
        if num >= 1 and num <= len(tarefas):
            removida = tarefas.pop(num - 1)
            feitas.pop(num - 1)
            print(f"'{removida}' removida!")
        else:
            print("numero invalido!")
    elif opcao == "5":
        print("tchau!")
        break
    else:
        print("opçao invalida!")