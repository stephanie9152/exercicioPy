cliente = { #dicionário vazio para armazenar as informações do cliente
    "nome": input("Digite o nome do cliente: \n"),
    "idade": int(input("Digite a idade do cliente: \n")),
    "cidade": input("Digite a cidade do cliente: \n"),
    "telefone": input("Digite o telefone do cliente: \n"),
}

print("Cadastro realizado com sucesso! \n") 
print(cliente) #exibe o dicionário com as informações do cliente