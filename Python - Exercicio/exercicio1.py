produtos  = []      
preços = []     

 # Cadastro de produtos e preços
produtos.append(input("Digite o nome do produto: \n -------------")) 
preços.append(float(input("Digite o preço do produto:  ")))

produtos.append(input("Digite o nome do produto: \n ------------- "))
preços.append(float(input("Digite o preço do produto: "))) 

produtos.append(input("Digite o nome do produto: \n ------------ "))
preços.append(float(input("Digite o preço do produto: "))) 

produtos.append(input("Digite o nome do produto: \n-----------"))
preços.append(float(input("Digite o preço do produto: ")))  

print("<-------------------------------------------------------->")

# Exibindo os produtos e preços cadastrados
print(produtos)
print(preços)

print(produtos[0], ":", preços[0] ("Pimeiro preço e produto"))
print(produtos[3], ":", preços[3] ("Ultimo preço e produto" ))

print("--------------------------------------------------------")

# Calculando a soma dos preços
soma = sum(preços)  
print("Soma dos produtos e preços:", soma)
print("Lista completa de produtos:", produtos)
print("Lista completa de preços:", preços)

# Atualizando o nome do primeiro produto
novoProduto = (input("Digite um novo do produto: \n-----------"))
produtos[0] = novoProduto   
print("Lista atualizada de produtos:", produtos)