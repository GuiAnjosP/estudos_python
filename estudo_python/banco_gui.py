nome = input("Digite o seu nome: ")
print(f"Seja bem-vindo {nome}, ao banco do Gui!")

saldo = 0

def ver_saldo():
    print(f"Seu saldo é: {saldo}")

def depositar():
    global saldo
    valor = float(input("Digite o valor que você deseja depositar: "))
    print(f"Você depositou R${valor}")
    saldo = saldo + valor
    
def sacar():
    global saldo
    valor = float(input("Digite o valor que você deseja sacar: "))
    if valor > saldo:
        print("Saldo insuficiente!")
    else:
        print(f"Você sacou R${valor}")
        saldo = saldo - valor 
        
while True:
    print("\n1 - Ver saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Sair")
    
    opcao = input("Digite uma opção: ")
    if opcao == "1":
        ver_saldo()
    elif opcao == "2":
        depositar()
    elif opcao == "3":
        sacar()
    elif opcao == "4":
        print("Saindo...")
        break
    else:
        print("Opção inválida")