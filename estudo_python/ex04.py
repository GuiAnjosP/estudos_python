def somar():
    num_one = int(input("Digite um número: "))
    num_two = int(input("Digite o outro número: "))
    print("O resultado é:", num_one + num_two)
    
def subtrair():
    num_one = int(input("Digite um número: "))
    num_two = int(input("Digite outro número: "))
    print("O resultado é", num_one - num_two)
    
opcao = input("Digite 1 para soma e 2 para subtração: ")

if opcao == "1":
    somar()
else:
    subtrair()