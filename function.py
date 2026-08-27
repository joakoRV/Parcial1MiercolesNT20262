def registrar_ingreso(vehiculos):
    contador = 0
    while contador < 15:
        print(f"\n--- Registro {contador + 1} de 15 ---")
        placa = input("Digite la placa del vehiculo: ")
        
        placa_activa = False
        for vehiculo in vehiculos:
            if vehiculo["placa"] == placa and vehiculo["activo"] == True:
                placa_activa = True
                break
        
        if placa_activa:
            print("Error: La placa ya esta activa en el parqueadero.")
            continue
        
        print("Tipos: Moto, Carro, Camioneta")
        tipo = input("Digite el tipo de vehiculo: ")
        print("Categorias: Asistente, Proveedor, Personal")
        categoria = input("Digite la categoria: ")
        
        hora_entrada = int(input("Digite la hora de entrada (6-20): "))
        if hora_entrada < 6 or hora_entrada > 20:
            print("Error: Hora debe estar entre 6 y 20.")
            continue
        
        vehiculo = {
            "placa": placa,
            "tipo": tipo,
            "categoria": categoria,
            "hora_entrada": hora_entrada,
            "hora_salida": 0,
            "valor_pagado": 0,
            "activo": True
        }
        vehiculos.append(vehiculo)
        contador += 1
        
        continuar = input("Desea registrar otro vehiculo? (s/n): ")
        if continuar.lower() != "s":
            break
    
    return vehiculos

def validar_cupo(vehiculos, capacidad):
    activos = 0
    for vehiculo in vehiculos:
        if vehiculo["activo"] == True:
            activos += 1
    
    if activos < capacidad:
        return True
    else:
        return False

def calcular_horas(hora_entrada, hora_salida):
    if hora_salida <= hora_entrada:
        return -1
    
    diferencia = hora_salida - hora_entrada
    if diferencia < 1:
        return 1
    else:
        return diferencia

def calcular_tarifa(tipo, categoria, horas):
    if tipo == "Moto":
        tarifa_base = 2000
    elif tipo == "Carro":
        tarifa_base = 3500
    elif tipo == "Camioneta":
        tarifa_base = 5000
    else:
        tarifa_base = 0
    
    valor_total = tarifa_base * horas
    
    if categoria == "Personal":
        descuento = 1.0
    elif categoria == "Proveedor":
        descuento = 0.2
    else:
        descuento = 0.0
    
    valor_final = valor_total - (valor_total * descuento)
    return valor_final

def registrar_salida(vehiculos, placa):
    vehiculo_encontrado = None
    for vehiculo in vehiculos:
        if vehiculo["placa"] == placa and vehiculo["activo"] == True:
            vehiculo_encontrado = vehiculo
            break
    
    if vehiculo_encontrado is None:
        print("Error: Placa no encontrada o no esta activa.")
        return False
    
    hora_salida = int(input("Digite la hora de salida: "))
    horas = calcular_horas(vehiculo_encontrado["hora_entrada"], hora_salida)
    
    if horas == -1:
        print("Error: Hora de salida invalida.")
        return False
    
    valor = calcular_tarifa(vehiculo_encontrado["tipo"], vehiculo_encontrado["categoria"], horas)
    
    vehiculo_encontrado["hora_salida"] = hora_salida
    vehiculo_encontrado["valor_pagado"] = valor
    vehiculo_encontrado["activo"] = False
    
    print(f"Salida registrada. Valor a pagar: ${valor}")
    return True

def generar_cierre(vehiculos):
    total_registrados = len(vehiculos)
    
    activos = 0
    ingresos_recaudados = 0
    total_horas = 0
    vehiculos_salieron = 0
    
    contador_moto = 0
    contador_carro = 0
    contador_camioneta = 0
    
    for vehiculo in vehiculos:
        if vehiculo["activo"] == True:
            activos += 1
        else:
            ingresos_recaudados += vehiculo["valor_pagado"]
            horas_permanencia = calcular_horas(vehiculo["hora_entrada"], vehiculo["hora_salida"])
            total_horas += horas_permanencia
            vehiculos_salieron += 1
        
        if vehiculo["tipo"] == "Moto":
            contador_moto += 1
        elif vehiculo["tipo"] == "Carro":
            contador_carro += 1
        elif vehiculo["tipo"] == "Camioneta":
            contador_camioneta += 1
    
    if vehiculos_salieron > 0:
        promedio_horas = total_horas / vehiculos_salieron
    else:
        promedio_horas = 0
    
    tipo_mas_frecuente = ""
    maximo = 0
    
    if contador_moto > maximo:
        maximo = contador_moto
        tipo_mas_frecuente = "Moto"
    
    if contador_carro > maximo:
        maximo = contador_carro
        tipo_mas_frecuente = "Carro"
    
    if contador_camioneta > maximo:
        maximo = contador_camioneta
        tipo_mas_frecuente = "Camioneta"
    
    print("\n=== REPORTE DE CIERRE ===")
    print(f"Total de vehiculos registrados: {total_registrados}")
    print(f"Vehiculos aun activos: {activos}")
    print(f"Ingresos recaudados: ${ingresos_recaudados}")
    print(f"Promedio de horas: {promedio_horas}")
    print(f"Tipo de vehiculo mas frecuente: {tipo_mas_frecuente}")