numConta = int(input("Digite o número da conta: \n")) 
saldo = float(input("Digite o saldo da conta: \n"))     
nomeCliente = input("Digite o nome do cliente: \n")

conta = (numConta, saldo, nomeCliente) #cria uma tupla com as informações da conta bancária
print(" Cadastro realizado com sucesso! \n")
print(conta) #exibe a tupla com as informações da conta bancária

