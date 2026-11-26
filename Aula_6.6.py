#criar um while que ira fazer a soma dos valores digitados pelo usuario
#se o usuario digitar 0 finaliza a soma

soma = 0
    
while True:
    valor = float(input("digite o valor: "))
    soma += valor
    if valor == 0:
        break
    soma += valor
print (f" A soma dos valores é: {soma}")