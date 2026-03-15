def login():
    usuario = input("Digite o nome de usuário: ")
    senha = input("Digite sua senha: ")
    
    if usuario == "Gui" and senha == "123":
        print("Login correto!")
    else:
        print("Login inválido!")
        
login()