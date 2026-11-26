#pegar a nota de 10 alunos (execicio1 da aula 5), para colocar no formato 'for i in range'

for i in range (10):
    Nome = input(" Digite o nome do Aluno: ")
    nota = float(input("Digite a nota: "))

    match nota:
        case i if i >= 9 and <= 10:
            print (f"Aluno: {Nome} O \nconceito da nota é Excelente \nnota: {nota}")
        case i if i >=7 and < 9:
            print (f"{Nome} O conceito da nota é Bom {nota}")
        case i if i >=5 and < 7:
            print (f"{Nome} O conceito da nota é Regular {nota}")
        case i if i <5:
            print (f"{Nome}O conceito da nota é Reprovado {nota}")
        case _:
            print ("Nota invalida")
