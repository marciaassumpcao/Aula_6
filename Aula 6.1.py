#vai percorrer cala elemento deste parametro.
#for  i in "senac":
    #print (i)

#for i in range (10):
    #if i == 5: 
        #break
    #print (i)

#for i in range (10):
    #if i == 2:
        #continue
    #if i == 4:
        #continue
    #if i == 6:
        #continue
    #if i == 8:
        #continue
    #print (i)

soma = 0
for i in range (5):
   numero = float(input("Digite um numero: "))
   #numero = float(input("Digite um numero diferente de {numero}: "))
   soma =  soma + numero
print (f" A soma dos seus numeros é: {soma}")
