#Calcular quantos dias um produto duraria se a pessoa usar X porçoes por dia. 

print("**** Calculadora de quantidade de proteina diaria ****"
      f"Recomenda- se (1.6)g a (2.2)g por kg corporal")
peso = float(input("Digite o seu peso em kg: "))
print(f"Recomenda-se que voce consuma entre {peso *1.6:.1f}g e {peso * 2.2:.1f}g de proteina diariamente.")



produto = input("Digite o nome do produto: ")
peso= float(input("Quantas kg tem o produto?  "))
porcao= float(input("Quantas porções que vc vai consumir no dia considerando cada scoop com 30g: "))


duracao = peso / (porcao * 30)  

print(f" O produto {produto} tera duração de {duracao:.1f} dias.")
