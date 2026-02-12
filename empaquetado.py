# Ejemplo de empaquetado y desempaquetado de listas
datos =[1,2,3,4,5]
print(f"lista original: {datos}")
"""copia_datos = []
for i in datos:
    copia_datos.append(i)"""
    # Otra forma de copiar una lista es utilizando el operador de asignación, pero esto no crea una nueva lista, sino que ambas variables apuntan al mismo objeto en memoria.
copia_datos = [*datos]
print(f"lista2 : {copia_datos}")  
copia_datos.append(6)
print(f"lista original : id {id(datos)  } - {datos}")
print(f"lista2: id {id(copia_datos)} - {copia_datos}")

def nombre_funcion(*args):
    print(f"Argumentos empaquetados: {args}") 
    # Si queremos desempaquetar los argumentos, podemos utilizar el operador de desempaquetado * para convertir la tupla de argumentos en una lista o en variables individuales.
nombre_funcion("diego", "alejadnro", "juan")
#**args se utiliza para empaquetar una cantidad variable de argumentos posicionales en una tupla, mientras que **kwargs se utiliza para empaquetar una cantidad variable de argumentos con nombre en un diccionario.
def impre_datos (**data):
    print(f"Argumentos empaquetados: {data}")   
impre_datos(nombre="diego", apellido="alejandro", edad=30)

diccionario = {"nombre": "diego", "apellido": "alejandro", "edad": 30}

#si no se ponen ** antes del diccionario, se pasará el diccionario completo como un solo argumento, en lugar de desempaquetar sus elementos como argumentos individuales.
#** sirve para desempaquetar un diccionario en argumentos con nombre, lo que permite pasar cada clave-valor del diccionario como un argumento separado a la función.
impre_datos(**diccionario)
#que es el empaquetado y desempaquetado de listas?
#El empaquetado y desempaquetado de listas es una técnica en Python que permite agrupar o separar elementos de una lista de manera flexible. El empaquetado se refiere a la agrupación de elementos en una lista, mientras que el desempaquetado se refiere a la separación de los elementos de una lista en variables individuales.


#ejercicio 
# estudiants
estudiantes : list = [
    ("Ana", 85, 90, 78, 92),
    ("Luis", 88, 76, 95),
    ("Carlos", 100, 98),
    ("María", 70, 80, 75, 85, 90)
]

resultados : dict = {}

# procesar cada estudiante usando unpacking extendido
for estudiante in estudiantes:
#aqui estamos desempaquetando la tupla de cada estudiante, donde el primer elemento se asigna a la variable "nombre" y el resto de los elementos se agrupan en la lista "calificaciones" utilizando el operador de desempaquetado *.
    nombre, *calificaciones = estudiante
    
    suma = 0
    for nota in calificaciones:
        suma += nota
    
    promedio = suma / len(calificaciones)
    
    resultados[nombre] = {
        "promedio": promedio,
        "max": max(calificaciones),
        "min": min(calificaciones)
    }

print("Diccionario de resultados:")
print(resultados)
print("-" * 40)

# determinar estudiante con mayor promedio
mayor_promedio = 0
mejor_estudiante = ""

for nombre, datos in resultados.items():
    if datos["promedio"] > mayor_promedio:
        mayor_promedio = datos["promedio"]
        mejor_estudiante = nombre

print(f"El estudiante con mayor promedio es {mejor_estudiante} con {mayor_promedio}")



#ejercicio 2
# Lista de transacciones (fecha, cliente, tipo, monto, moneda)
transacciones = [
    ("2024-01-10", "Ana", "deposito", 5000, "MXN"),
    ("2024-01-12", "Luis", "retiro", 1500, "MXN"),
    ("2024-01-15", "Ana", "retiro", 2000, "MXN"),
    ("2024-01-18", "Carlos", "deposito", 7000, "MXN")
]

# Diccionario para guardar
balances = {}

# Usando unpacking en el ciclo
for fecha, cliente, tipo, monto, moneda in transacciones:
    
    # Si el cliente no existe en el diccionario,se inicializa su balance en 0
    if cliente not in balances:
        balances[cliente] = 0
    
    # Si es depósito, suma
    if tipo == "deposito":
        balances[cliente] += monto
    
    # Si es retiro, resta
    elif tipo == "retiro":
        balances[cliente] -= monto

# Mostrar balances finales
print("Balances finales por cliente:")
for cliente, balance in balances.items():
    print(f"{cliente}: ${balance}")

# Determinar el cliente con mayor balance (usando unpacking)
cliente_mayor, balance_mayor = max(balances.items(), key=lambda item: item[1])

print("\nCliente con mayor balance:")
print(f"{cliente_mayor} con ${balance_mayor}")


#ejercicio 3

# configuracion normal 
config_base = {
    "host": "localhost",
    "port": 3306,
    "debug": False
}

# Configuración para desarrollador
config_desarrollo = {
    "debug": True,
    "log_level": "verbose"
}

# Configuración para producción
config_produccion = {
    "host": "192.168.1.10",
    "log_level": "error"
}

#  Configuración para desarrollo
config_final_dev = {**config_base, **config_desarrollo}

#  Configuración  para producción
config_final_prod = {**config_base, **config_produccion}

print("Configuración Desarrollo:")
print(config_final_dev)

print("\nConfiguración Producción:")
print(config_final_prod)


#  Función conectar normal
def conectar(host, port, debug, log_level="info"):
    print("\nConectando con configuración:")
    print(f"Host: {host}")
    print(f"Puerto: {port}")
    print(f"Debug: {debug}")
    print(f"Nivel de log: {log_level}")

# Llamando la función con unpacking
conectar(**config_final_dev)
conectar(**config_final_prod)


# 4️ Versión flexible con **kwargs
def conectar_flexible(**kwargs):
    print("\nConectando (versión flexible):")
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")

# Llamadas
conectar_flexible(**config_final_dev)
conectar_flexible(**config_final_prod)
