# Operadores lógicos
# AND ambos precisam ser verdadeiros
# OR um ou outro ou ambos precisam ser verdadeiros  
# NOT não inverte o valor lógico

#para dirigir a pessoa tem que ser maior que 18 anos e ter habilitação

#idade = int(input("Digite sua idade: "))
#carteira = input("Você tem carteira de motorista? (s/n): ")

#verificacao = idade >= 18 and carteira == "s"
#print("Você pode dirigir?", verificacao)

usuario = input("Digite seu nome de usuario: ")
senha = input("Digite sua senha:  ")

acesso = usuario == "admin" and senha == "1234"
if acesso == True:
    print("Acesso permitido")
else:
    print("Acesso negado")
