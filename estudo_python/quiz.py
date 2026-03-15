print("Seja muito bem-vindo ao Quiz do Guilherme!")
answer_user = input("Quer começar (S/N)?")
if answer_user != "S":
    quit()
score = 0
    
print("Começando...")
print("1 - Quem foi a primeira programadora mulher? \n (A) Ada Lovelace \n (B) Judit Polgar \n (C) Maria Sharapova \n (D) Marie Curie")
answer_1 = input("Resposta:")

if answer_1 == "A":
    print("Corrreto!")
    score = score + 1
else:
    print("Incorreto!")
    
print("2 - Quais dessas opções não é uma linguagem de programação? \n (A) Python \n (B) JavaScript \n (C) SpaceX \n (D) Lua")
answer_1 = input("Resposta:")

if answer_1 == "C":
    print("Corrreto!")
    score = score + 1
else:
    print("Incorreto!")
    
print("3 - Qual sistema numérico o computador utiliza? \n (A) Decimal \n (B) Binário \n (C) Octal \n (D) Hexadecimal")
answer_1 = input("Resposta:")

if answer_1 == "B":
    print("Corrreto!")
    score = score + 1
else:
    print("Incorreto!")
    
print("4 - Qual componente é conhecido como o cérebro do computador? \n (A) Memória RAM \n (B) Disco Rígido (HD) \n (C) Placa de Vídeo \n (D) Processador (CPU)")
answer_1 = input("Resposta:")

if answer_1 == "D":
    print("Corrreto!")
    score = score + 1
else:
    print("Incorreto!")
    
print("5 - Quais destes é um Sistema Operacional? \n (A) Microsoft Word \n (B) Google Chrome \n (C) Windows \n (D) Adobe Photoshop")
answer_1 = input("Resposta:")

if answer_1 == "C":
    print("Corrreto!")
    score = score + 1
else:
    print("Incorreto!")

print(f"O quiz acabou... Sua pontuação foi {score}/5")
    
