#Seu filho pode ir a Portugal?

nome = input("Digite o nome do seu filho: ")
idade = int(input(f"Digite a idade do {nome}: "))

if idade >= 18:
    print(f"Seu filho {nome} pode ir a Portugal sozinho.")
elif idade >=12:
    print(f"Seu filho {nome} pode ir acompanhado pela aeromoça ou um dos pais")
else:
    print(f"Seu filho {nome} não pode viajar sozinho!)")