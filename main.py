import random
print("Rama 2 :v ")

if 3==1+2:
  print("1+2==3")
  print("la operacion ha sido completada correctamente")
else:
    print("No esta bien la operacion")

def randomNumber():
    return random.randint(1,10)

print(randomNumber())
answergood=False
while answergood==False:
    try:
        respuesta=int(input("Quiere salir?,  1=si, 2=no"))
        answergood=True
        break
    except ValueError:
        print("Ingresa un numero porfavor")
if respuesta==1:
   print("Finalisando programa")
   exit()
LastGood=True
while True:
   number=randomNumber()
   try:
    answer=int(input("Adivine el numero del 1 al 10"))
    if answer==number:
       print("¡Excelente! !Has adivinado el numero¡")
       while True:
        try:
            input2=int(input("¿Quieres volver a intentarlo? Ingrese 1=si 2=no"))
            if input2==1:
                break
            elif input2==2:
                 exit()
        except ValueError:
                print("Umm, escribe un numero porfavor")
    else:
        print("Uhh, lo lamento, ese no es el numero")
       
   except ValueError:
        print("Ups, ingresa un numero porfavor, porcierto el numero ha cambiado")

   

  
