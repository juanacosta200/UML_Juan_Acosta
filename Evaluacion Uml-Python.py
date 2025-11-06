print("Este año hay 5 festivales, escoja el festival al que quiere ir")
print("1. Festival Felices Fiestas")
print("2. Festival Ciudad Rock")
print("3. Festival Romántico")
print("4. Festival Vallenatero")
print("5. Festival Salsero")

fest = int(input("Escoge el festival al que quieres ir: "))
ingre = input("Ingrese (si) si desea comprar boletas: ")

while (ingre == "si"):
    print("Para comprar los boletos debes responder las preguntas a continuación")
    nom = input("Ingrese su nombre: ")
    edad = int(input("Ingrese su edad (recuerde que para estar en el evento debe ser mayor de edad): "))

    if edad < 18:
        print("No puede ingresar al evento")
    else:
        metodopago = int(input("Desea pagar con PSE ingrese 1, o transferencia bancaria ingrese 2: "))
        match metodopago:
            case 1:
                print("Escanee el siguiente código para realizar el pago")
            case 2:
                print("325681862783 este es el número de cuenta al que debe hacer la transferencia")
            case _:
                print("Método de pago no válido")

    print("Proceso finalizado, a continuación generaremos un código QR que deberá mostrar al ingreso del evento")
    ingre = input("¿Desea comprar otra boleta? (si/no): ")
    print("1. Festival Felices Fiestas")
    print("2. Festival Ciudad Rock")
    print("3. Festival Romántico")
    print("4. Festival Vallenatero")
    print("5. Festival Salsero")
    fest = int(input("Escoge el festival al que quieres ir: "))
    
    
            