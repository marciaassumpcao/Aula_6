
contador = 0
elegiveis = 0

while contador < 10:
    nome = input("digite o nome:")
    idade = int(input("digite a idade: "))

    if idade >= 18:
        print ("Candidato elegível")   
        elegiveis += 1
    else:
        print (" Candidato Inelegível")
    contador += 1
print (f"Candidatos elegíveis: {elegiveis}")