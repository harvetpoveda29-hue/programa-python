#definimos la logica del módulo como una función
def calcular_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


#Datos Iniciales
sesiones_clientes = [
    ["Cli-101", 200, 10],  
    ["Cli-102", 45, 5],    
    ["Cli-103", 120, 6],  
    ["Cli-104", 300, 2],    
    ["Cli-105", 150, 9]    
]

# 2. Procesamiento y Generación del Informe
print("INFORME DE COMPROMISO DE CLIENTES")
print(f"{'ID Cliente':<15} | {'Clasificación':<15}")


for sesion in sesiones_clientes:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    
    # Llamada al módulo (función)
    clasificacion = calcular_compromiso(duracion, clics)
    
    # Imprimir fila del informe
    print(f"{id_cliente:<15} | {clasificacion:<15}")

