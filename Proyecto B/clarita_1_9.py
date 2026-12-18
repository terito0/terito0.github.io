
#act 1

# numero = int (input("Ingresá un número: "))
# doble = numero*2

# print ("el doble de ", numero, " es ", doble)

#-------------------------------------------------------------

#act 2

# numero = int (input("Ingresá un número: "))
# siguiente = numero+1

# print ("el siguiente de ", numero, " es ", siguiente)

#-------------------------------------------------------------

#act 3

# numero1 = int (input("Ingresá el número1: "))
# numero2 = int (input("Ingresá el numero2: "))

# suma = numero1+numero2

# print ("la suma de ", numero1, " y ", numero2)

#-------------------------------------------------------------

#act 4

#numero1 = int (input("Ingresá el número1: "))
# numero2 = int (input("Ingresá el numero2: "))

# promedio = (numero1+numero2)/2

# print ("el promedio de los números ingresados es: ", promedio)

#-------------------------------------------------------------

#act 5

# x = int (input("Ingrese el valor de X:"))

# y = x + 5

# print ("x = ", x, "y = ", y)

#--------------------------------------------------------------------------------------------------

# import random
# seguir = True
# contador = 0
# while (seguir):
#     dado = random.randint (1,6)
#     contador = contador+1

#     if dado == 6 :
#         seguir = False
#         print ("te toco lavar los platos")

#     else :
#         seguir
#         print ("salio el ", dado, " no lavas los platos, por ahora")

# print ("el dado se tiro ", contador, " veces")

#------------------------------------------------------------------------------------------------------

# import random
# contador = 0
# for i in range(4):
#      print ("Inicio de nueva partida")
#      seguir = True
#      vidas = 10
#      while (seguir):
#          puertacorrecta = random.randint (1,3)
#          numerousuario = int (input("elegi un numero del 1-3: "))

#          if puertacorrecta == numerousuario:
#              seguir = False
#              print ("Felicidades, pudiste escapar!!")
#              contador = contador+1

#          else :
#              print ("intrentalo denuevo")
#              vidas = vidas-2
#              print ("Tenes ", vidas, " vidas")

#          if vidas<=0:
#              print ("perdiste, te quedaste sin vidas")
#              seguir = False

# print ("ganaste ", contador, " partidas")

#------------------------------------------------------------------------------------------------------

import random

vida_jugador = 100
vida_monstruo = 100

def ataque():
    return random.randint(5, 15)

# Batalla
while vida_jugador > 0 and vida_monstruo > 0:
    
    # Ataque del jugador
    daño_jugador = ataque()
    vida_monstruo -= daño_jugador
    print("El jugador ataca y hace", daño_jugador, "de daño.")
    
    # Comprobar si el monstruo sigue vivo
    if vida_monstruo <= 0:
        break

    daño_monstruo = ataque()
    vida_jugador -= daño_monstruo
    print("El monstruo ataca y hace", daño_monstruo, "de daño.")

    print("Vida del jugador:", vida_jugador)
    print("Vida del monstruo:", vida_monstruo)
    print("-------------------------")

if vida_jugador <= 0:
    print("El jugador perdió la batalla.")
elif vida_monstruo <= 0:
    print("El monstruo perdió la batalla.")