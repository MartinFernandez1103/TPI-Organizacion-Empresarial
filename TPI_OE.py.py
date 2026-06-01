#UTN - TUP
#Materia: Organización Empresarial
#Alumnos: Fernandez Martin (Comision 4) Y Fernandez Facundo (Comision 14)
#Dni: 48.400.007 - 45.456.939
#Trabajo Practico Integrador: Simulador de chatbot de pedidos


#1. PERSISTENCIA DE INFORMACIÓN (BASE DE DATOS SIMULADA)
MENU_COMIDAS = {
    "1": {"nombre": "Hamburguesa Simple", "precio": 7500, "stock": 15},
    "2": {"nombre": "Hamburguesa Doble", "precio": 9000, "stock": 12},
    "3": {"nombre": "Hamburguesa Completa", "precio": 10500, "stock": 10},
    "4": {"nombre": "Pizza Muzzarella", "precio": 13000, "stock": 10},
    "5": {"nombre": "Pizza Napolitana", "precio": 15800, "stock": 8},
    "6": {"nombre": "Pizza Calabresa", "precio": 16500, "stock": 12},
    "7": {"nombre": "Empanadas (Docena) de Carne", "precio": 20000, "stock": 15},
    "8": {"nombre": "Empanadas (Docena) de Pollo", "precio": 18000, "stock": 15},
    "9": {"nombre": "Empanadas (Docena) de Pescado", "precio": 22000, "stock": 10}
}

MENU_BEBIDAS = {
    "1": {"nombre": "Coca-Cola", "precio": 2500, "con_alcohol": False},
    "2": {"nombre": "Fanta", "precio": 2500, "con_alcohol": False},
    "3": {"nombre": "Sprite", "precio": 2500, "con_alcohol": False},
    "4": {"nombre": "Cerveza Heineken", "precio": 5000, "con_alcohol": True},
    "5": {"nombre": "Cerveza Brahma", "precio": 4000, "con_alcohol": True},
    "6": {"nombre": "Cerveza Imperial", "precio": 4500, "con_alcohol": True},
    "7": {"nombre": "Sin bebida", "precio": 0, "con_alcohol": False}
}

ZONAS_COBERTURA = {
    "centro": 1500,
    "godoy cruz": 2200,
    "guaymallen": 2200
}

#2. INITIALIZACIÓN DE VARIABLES DE SESIÓN (MEMORIA DEL BOT)
estado_actual = 0  # Comienza en bienvenida y comida
carrito = {}
edad_usuario = 0
tipo_entrega = ""
barrio_usuario = ""
monto_total = 0.0

#Constantes de control para legibilidad
BIENVENIDA_COMIDA = 0
SELECCION_BEBIDA = 1
VALIDACION_EDAD = 2
METODO_DESPACHO = 3
VALIDACION_BARRIO = 4
CONFIRMACION_PAGO = 5

print("-" * 60)
print("SISTEMA DE GESTIÓN DE PEDIDOS - SIMULADOR WHATSAPP BOT")
print("Escriba 'SALIR' en cualquier momento para cerrar el simulador.")
print("-" * 60)

#3. BUCLE PRINCIPAL DE LA CONVERSACIÓN
ejecutando = True
while ejecutando:
    

    # ESTADO 0: BIENVENIDA Y MENÚ DE COMIDAS
    if estado_actual == BIENVENIDA_COMIDA:
        print("\nBot: ¡Hola! Bienvenido a nuestro servicio de pedidos.")
        print("¿Qué te gustaría comer hoy? Seleccioná una opción numérica:")
        for clave, data in MENU_COMIDAS.items():
            print(f"  [{clave}] {data['nombre']} -> ${data['precio']} (Disponibles: {data['stock']})")
        
        entrada = input("\nCliente: ").strip()
        
        if entrada.upper() == "SALIR":
            ejecutando = False
        elif entrada in MENU_COMIDAS:
            if MENU_COMIDAS[entrada]["stock"] > 0:
                #Guardamos la selección en el carrito
                carrito["comida_id"] = entrada
                carrito["comida_nombre"] = MENU_COMIDAS[entrada]["nombre"]
                carrito["comida_precio"] = MENU_COMIDAS[entrada]["precio"]
                
                #Transición de estado
                estado_actual = SELECCION_BEBIDA
            else:
                print("\nBot: Disculpá, nos quedamos sin stock de ese producto. Elegí otra opción.")
        else:
            print("\n[ERROR] Opción inválida. Por favor, ingresá un número del menú (1 al 9).")

    
    #ESTADO 1: SELECCIÓN DE BEBIDAS
    
    elif estado_actual == SELECCION_BEBIDA:
        print(f"\nBot: Genial, sumamos {carrito['comida_nombre']} a tu pedido.")
        print("Ahora, elegí tu bebida:")
        for clave, data in MENU_BEBIDAS.items():
            tipo = "(Con Alcohol)" if data['con_alcohol'] else "(Sin Alcohol)"
            print(f"  [{clave}] {data['nombre']} -> ${data['precio']} {tipo}")
            
        entrada = input("\nCliente: ").strip()
        
        if entrada.upper() == "SALIR":
            ejecutando = False
        elif entrada in MENU_BEBIDAS:
            carrito["bebida_nombre"] = MENU_BEBIDAS[entrada]["nombre"]
            carrito["bebida_precio"] = MENU_BEBIDAS[entrada]["precio"]
            
            #COMPUERTA LOGICA: Requiere validación de edad?
            if MENU_BEBIDAS[entrada]["con_alcohol"]:
                estado_actual = VALIDACION_EDAD
            else:
                estado_actual = METODO_DESPACHO
        else:
            print("\n[ERROR] Opción inválida. Seleccioná un número del 1 al 6.")

    
    #ESTADO 2: COMPUERTA DE VALIDACIÓN DE EDAD
    
    elif estado_actual == VALIDACION_EDAD:
        print("\nBot: Para poder venderte bebidas alcohólicas, por cuestiones legales, requiero saber tu edad.")
        entrada = input("Por favor, ingresá tu edad (en números): ").strip()
        
        if entrada.upper() == "SALIR":
            ejecutando = False
        elif entrada.isdigit():  #Validación manual de tipo de dato numérico entero
            edad_usuario = int(entrada)
            
            # COMPUERTA LOGICA XOR
            if edad_usuario >= 18:
                print("Bot: Edad verificada con éxito.")
                estado_actual = METODO_DESPACHO
            else:
                print("\nBot: Lo sentimos, no se permite el expendio de alcohol a menores de 18 años.")
                print("Se removerá la bebida con alcohol de tu carrito.")
                #Camino Infeliz: Limpiamos bebida y lo devolvemos al menú de bebidas
                carrito.pop("bebida_nombre", None)
                carrito.pop("bebida_precio", None)
                estado_actual = SELECCION_BEBIDA
        else:
            print("\n[ERROR] Entrada no válida. Por favor, ingresá tu edad usando únicamente números enteros.")

    
    #ESTADO 3: MÉTODO DE DESPACHO (LOGÍSTICA)
   
    elif estado_actual == METODO_DESPACHO:
        print("\nBot: ¿Cómo querés recibir tu pedido?")
        print("  [1] Retiro en el local (Sin costo adicional)")
        print("  [2] Delivery a domicilio")
        
        entrada = input("\nCliente: ").strip()
        
        if entrada.upper() == "SALIR":
            ejecutando = False
        elif entrada == "1":
            tipo_entrega = "Retiro en local"
            barrio_usuario = "N/A"
            costo_envio = 0.0
            estado_actual = CONFIRMACION_PAGO
        elif entrada == "2":
            tipo_entrega = "Delivery"
            estado_actual = VALIDACION_BARRIO
        else:
            print("\n[ERROR] Opción inválida. Presioná 1 para Retirar o 2 para Delivery.")

    
    #ESTADO 4: VALIDACIÓN GEOGRÁFICA DE COBERTURA
    
    elif estado_actual == VALIDACION_BARRIO:
        print("\nBot: Por favor, ingresá el nombre de tu barrio para verificar si tenemos cobertura:")
        print("  (Zonas habilitadas: Centro, Godoy Cruz, Guaymallen)")
        
        entrada = input("\nCliente: ").strip().lower()
        
        if entrada.upper() == "SALIR":
            ejecutando = False
        elif entrada in ZONAS_COBERTURA:
            barrio_usuario = entrada.capitalize()
            costo_envio = ZONAS_COBERTURA[entrada]
            estado_actual = CONFIRMACION_PAGO
        else:
            #Camino Infeliz logístico
            print(f"\nBot: Lamentablemente no contamos con repartidores en la zona '{entrada}'.")
            print("¿Qué preferís hacer?")
            print("  [1] Cambiar método a Retiro en local")
            print("  [2] Cancelar el pedido por completo y empezar de nuevo")
            
            opcion_desvio = input("\nCliente: ").strip()
            if opcion_desvio == "1":
                tipo_entrega = "Retiro en local"
                barrio_usuario = "N/A"
                costo_envio = 0.0
                estado_actual = CONFIRMACION_PAGO
            elif opcion_desvio == "2":
                print("\nBot: Pedido cancelado correctamente. Sesión reiniciada.")
                carrito = {}
                estado_actual = BIENVENIDA_COMIDA
            else:
                print("\n[ERROR] Opción no válida. Regresando a la solicitud de barrio.")

    
    # ESTADO 5: EMISIÓN DE FACTURA SIMULADA Y CIERRE ADMINISTRATIVO

    elif estado_actual == CONFIRMACION_PAGO:
        monto_productos = carrito["comida_precio"] + carrito["bebida_precio"]
        monto_total = monto_productos + costo_envio
        
        print("\n" + "="*40)
        print("Bot: AQUÍ ESTÁ EL RESUMEN DE TU COMPRA:")
        print("="*40)
        print(f"  • Plato: {carrito['comida_nombre']} (${carrito['comida_precio']})")
        print(f"  • Bebida: {carrito['bebida_nombre']} (${carrito['bebida_precio']})")
        print(f"  • Tipo de Entrega: {tipo_entrega}")
        if tipo_entrega == "Delivery":
            print(f"  • Barrio de Envío: {barrio_usuario} (${costo_envio})")
        print("-" * 40)
        print(f"  TOTAL CONSOLIDADO: ${monto_total}")
        print("="*40)
        print("\n¿Cómo preferís abonar?")
        print("  [1] Efectivo / Pago en local")
        print("  [2] Transferencia Bancaria (Mercado Pago)")
        
        entrada = input("\nCliente: ").strip()
        
        if entrada.upper() == "SALIR":
            ejecutando = False
        elif entrada in ["1", "2"]:
            metodo_pago = "Efectivo" if entrada == "1" else "Transferencia"
            
            if metodo_pago == "Transferencia":
                print("\nBot: Por favor, realiza la transferencia al ALIAS: comida.utn.mp")
                print("Monto exacto a transferir: $" + str(monto_total))
                input("Presioná [ENTER] una vez que hayas enviado el comprobante por acá...")
            
            #REGISTRO DE TRANSACCIÓN: Descontamos stock de la base de datos de manera definitiva
            id_comida = carrito["comida_id"]
            MENU_COMIDAS[id_comida]["stock"] -= 1
            
            print("\nBot: ¡Perfecto! Tu pedido ha sido procesado con éxito y ya entró a la cocina.")
            print("¡Muchas gracias por elegirnos!")
            
            #Preguntamos si quiere reiniciar otra simulación o terminar el script
            print("\n¿Deseás realizar otro pedido?")
            print("  [1] Sí, iniciar nueva sesión")
            print("  [2] No, cerrar el programa")
            opcion_final = input("\nCliente: ").strip()
            
            if opcion_final == "1":
                #Limpieza total de variables de control para el próximo ciclo
                carrito = {}
                edad_usuario = 0
                tipo_entrega = ""
                barrio_usuario = ""
                monto_total = 0.0
                estado_actual = BIENVENIDA_COMIDA
            else:
                ejecutando = False
        else:
            print("\n[ERROR] Opción inválida. Elegí 1 para Efectivo o 2 para Transferencia.")

print("\nSimulador cerrado. ¡Hasta la próxima!")