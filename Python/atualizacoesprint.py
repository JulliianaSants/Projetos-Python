nome= input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
fruta_favorita =input("Digite sua fruta favorita: ")
quantidade_filhos= int(input("Digite o numero de filhos que vc tem: "))
filhos = []

for i in range (quantidade_filhos):
    nome_filho = input(f"Digite o nome do filho: ")
    idade_filho = int(input("Digite a idade do seu filho:"))
    
    filho = {
        "nome": nome_filho,
        "idade": idade_filho
    }
    filhos.append(filho)        
    
    #sem f string
#print("Hello, ", nome, "! Voçê tem ", idade, "anos.")

# f string
print(
      f"Hello, {nome}!"
      f" Voçê tem {idade} anos."
      f"E a sua futa favorita é {fruta_favorita}."
      f"Daqui a 10 anos, você {nome} terá {idade + 10} anos."
      )
print(f"Voçê tem {quantidade_filhos} filhos."
      f" e daqui 10 anos ele(s) terá(ão) {[filho['idade'] + 10 for filho in filhos]} anos.")