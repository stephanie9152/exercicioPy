estoque = [] #lista vazia para armazenar os produtos
Quantidade = []

estoque.append(input( "Digite o nome do produto:  \n ")) #adiciona o nome do produto à lista estoque
Quantidade.append(float(input("Digite a quantidade:\n ")))

estoque.append(input(" Digite o nome do produto: \n "))
Quantidade.append(float(input("Digite a quantidade:\n")))

estoque.append(input( "Digite o nome do produto: \n "))
Quantidade.append(float(input("Digite a quantidade:\n")))

estoque.append(input("Digite o nome do produto: \n "))
Quantidade.append(float(input("Digite a quantidade:\n")))

estoque.append(input("Digite o nome do produto: \n "))
Quantidade.append(float(input("Digite a quantidade:\n")))

print ("--------------------------------------------\n")

print(estoque) #exibe a lista de produtos cadastrados
print(estoque[0], "\n")
print(estoque[3], "\n")

soma = Quantidade[0] + Quantidade[1] + Quantidade[2] + Quantidade[3] #soma as quantidades dos produtos cadastrados
print("Existem ", soma, " produtos no estoque")