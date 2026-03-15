tarefas = []

def menu():
    print("\n===== TO-DO LIST =====")
    print("1 - Adicionar tarefa")
    print("2 - Ver tarefas")
    print("3 - Concluir tarefa")
    print("4 - Sair")

while True:
    menu()
    opcao = input("\nEscolha: ")

    if opcao == "1":
        tarefa = input("Nova tarefa: ")
        tarefas.append({"texto": tarefa, "feita": False})
        print("✅ Tarefa adicionada!")

    elif opcao == "2":
        if not tarefas:
            print("Nenhuma tarefa ainda.")
        for i, t in enumerate(tarefas, 1):
            status = "✔" if t["feita"] else "○"
            print(f"  {status} {i}. {t['texto']}")

    elif opcao == "3":
        opcao2 = int(input("Número da tarefa concluída: ")) - 1
        if 0 <= opcao2 < len(tarefas):
            tarefas[opcao2]["feita"] = True
            print("🎉 Tarefa concluída!")

    elif opcao == "4":
        print("Até logo!")
        break