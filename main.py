from function import registrar_ingreso, validar_cupo, registrar_salida, generar_cierre

vehiculos=[]
capacidad=10

if validar_cupo(vehiculos, capacidad):
    vehiculos=registrar_ingreso(vehiculos)

placa_salida=input("Digite la placa del vehiculo para salir: ")
registrar_salida(vehiculos, placa_salida)

generar_cierre(vehiculos)
