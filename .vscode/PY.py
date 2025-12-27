idade = 30
mudança = (idade + 5 )
print("numero inicial 30 mais o resultado da adicao do numero 5,",  mudança)
idade = 30
mudança = (idade - 5)
print("numero inicial 30 mais o resultado da subtracao do numero 5,", mudança)
codigo1 = 10 % 3

print("sobrou da divisao dos doces exatamente:", codigo1, "doce!")
 

idadepermitida= 25
idadenaopermitida = 25
idadesite = idadenaopermitida >= idadepermitida 
print(idadesite)

moedas = "chuv"
item = "gu"
resultado = ((moedas == "chuva")or(item == "Guarda chuva"))

print(resultado)


ehligado = False

if ehligado:

  print("executou comando")  


nivelfome = "1"
if nivelfome != 1: 
   print( "vc esta com a vida baixa")

elif nivelfome == 2: 
   print("vc esta com vida mediana")
else :
   print("esta com a vida cheia")   


fruta = "banana"
 
match fruta:
    case "banana" | "morango":  # Use o pipe | para "ou"
        print("vitamina de "  +  fruta)
    case "laranja":
        print("suco de laranja")
    case "pera":
        print("suco de pera")
    case _:
        print("suco generico")

for contador in range(0):
    print(contador)
    print("aumentador o contador")


frutas = ["maçã", "banana", "uva"]

for indice, fruta in enumerate(frutas):
    print(f"{indice + 1} lugar: {fruta}")


total_pocoes = 0
for contador in range(0):
    print(f"tomou poção de vida: {contador}")

    total_pocoes += 1 

print(f"{total_pocoes} totais")


contador = 3
while contador < 3:
    print("ola")
    contador += 1
