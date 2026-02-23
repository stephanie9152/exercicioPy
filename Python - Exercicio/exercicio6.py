produtos = [] #lista vazia para armazenar os produtos e suas quantidades
Produto = input("Digite o nome do produto: \n")
precoProduto = float(input("Digite o preço do produto: \n"))
quantidadeProduto = int(input("Digite a quantidade do produto: \n"))
Produto = input("Digite o nome do produto: \n")
precoProduto = float(input("Digite o preço do produto: \n"))
quantidadeProduto = int(input("Digite a quantidade do produto: \n"))


TuplaProduto = (Produto, precoProduto) #cria uma tupla com o nome e preço do produto
Quantidade ={"quantidade": quantidadeProduto} #cria um dicionário com a quantidade do produto
produtos.append((TuplaProduto, Quantidade)) #adiciona a tupla e o dicionário à lista de produtos

print("Cadastro realizado com sucesso! \n")

print(TuplaProduto, "\n")
print(Quantidade, "\n")
print(produtos, "\n")