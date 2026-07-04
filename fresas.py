cantidad_fresas = 0
fresas_compradas = int(input("ingrese la cantidad de fresas que quiere retirar: "))

if(cantidad_fresas == 0):
    print(("Una fresa disculpa, no tiene más fresas o no a guardado ninguna aun."))
elif(fresas_compradas > cantidad_fresas) :
    print("No tiene suficientes fresas.")
else:
    print("Aprobado, tus fresas estan en camino. Gracias por confiar en nuestro banco de fresas.")