#ejercicio 1
nombre = input("Ingrese el nombre del cliente: ")
while not nombre.isalpha():
    print("Error: Nombre inválido. Ingrese un nombre: ")
    nombre = input("Ingrese el nombre del cliente: ")

cantidad_productos = input("Ingrese la cantidad de productos que desea comprar: ")

while not cantidad_productos.isdigit() or int(cantidad_productos) <= 0:
    print("Error: Ingrese una cantidad válida de productos.")
    cantidad_productos = input("Cantidad inválida. Ingrese la cantidad de productos que desea comprar: ")

cantidad_productos = int(cantidad_productos)

total_sin_descuento = 0
total_con_descuento = 0

print()
print(f"cliente: {nombre}")
print(f"Cantidad de productos: {cantidad_productos}")

for i in range(cantidad_productos):

    precio = input(f"producto {i + 1} - Ingrese el precio del producto: ")

    while not precio.isdigit():
          precio = input("Error: Ingrese un precio válido para el producto: ")

    precio = int(precio)
    precio_original = precio

    total_sin_descuento += precio_original

    descuento = input("¿Tiene descuento? (s/n): ").lower()

    while descuento != "s" and descuento != "n":
          descuento = input("Error: Ingrese 's' o 'n': ").lower()

    print(f"producto {i + 1} - Precio original: ${precio_original:.2f}")
    if descuento == "s":
       precio = precio * 0.90  
 
    total_con_descuento += precio

ahorro = total_sin_descuento - total_con_descuento

promedio = total_con_descuento / cantidad_productos

print()
print("-----RESUMEN DE LA COMPRA-----")
print(f"cliente: {nombre}")
print(f"Total sin descuento: ${total_sin_descuento:.2f}")
print(f"Total con descuento: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${ahorro:.2f}")
print(f"Promedio de precio por producto: ${promedio:.2f}")

#ejercicio 2
usuario_correcto = "alumno" 
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3:
      print(f"Intento {intentos + 1}/3")

      usuario = input("Ingrese el nombre de usuario: ")
      clave = input("Ingrese la contraseña: ")

      if usuario == usuario_correcto and clave == clave_correcta:
          acceso = True
          break
      else:
          print("Usuario o contraseña incorrectos.")
          intentos += 1

if not acceso:
      print("Cuenta bloqueada.")

if acceso:
          while True:
                print()
                print("1. Estado")
                print("2. Cambiar Clave")
                print("3. Mensaje")
                print("4. Salir")
    
                opcion = input("opción: ")

                while not opcion.isdigit():
                      print("Error: Ingrese un número válido para la opción.")
                      opcion = input("opción: ")

                opcion = int(opcion)

                while opcion < 1 or opcion > 4:
                      print("Error: Opción fuera de rango")
                      opcion = input("opción: ")

                      while not opcion.isdigit():
                            print("Error: Ingrese un número válido para la opción.")
                            opcion = input("opción: ")

                      opcion = int(opcion)

                if opcion == 1:
                    print("Estado: inscripto")
                elif opcion == 2:
                    nueva_clave = input("Ingrese la nueva clave: ")

                    if len(nueva_clave) < 6:
                        print("Error: La clave debe tener al menos 6 caracteres.")
                    else:
                         confirmacion = input("Confirmar la nueva clave: ")
                         if nueva_clave == confirmacion:
                                clave_correcta = nueva_clave
                                print("Clave cambiada exitosamente.")
                         else: 
                            print("Las claves no coinciden.")

                elif opcion == 3:
                    print("Seguí avanzando hacia tus objetivos.")

                elif opcion == 4:
                    print("Sesión finalizada.")
                    break

#ejercicio 3
operador = input("Ingrese el nombre del operador: ")

while not operador.isalpha():
    print("Error: Nombre inválido.")
    operador = input("Ingrese el nombre del operador: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:
    print()
    print("===== AGENDA DE TURNOS =====")
    print("1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Mostrar agenda del día")
    print("4) Ver resumen general")
    print("5) Salir")

    opcion = input("Ingrese una opción (1-5): ")

    while not opcion.isdigit():
        print("Error: Ingrese un número válido para la opción.")
        opcion = input("Ingrese una opción (1-5): ")

    opcion = int(opcion)

    while opcion < 1 or opcion > 5:
        print("Error: Opción fuera de rango.")
        opcion = input("Ingrese una opción (1-5): ")

        while not opcion.isdigit():
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        opcion = int(opcion)

    if opcion == 1:
        dia = input("Seleccione el dia (1) Lunes, 2) Martes): ")

        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("Error: Ingrese un número válido para el día.")
            dia = input("Seleccione el dia (1) Lunes, 2) Martes): ")

        dia = int(dia)

        paciente = input("Ingrese el nombre del paciente: ")

        while not paciente.isalpha():
            print("Error: Nombre inválido.")
            paciente = input("Ingrese el nombre del paciente: ")

        if dia == 1:

            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error: El paciente ya tiene un turno reservado para el lunes.")

            elif lunes1 == "":
                lunes1 = paciente
                print(f"Turno reservado para {paciente} correctamente.")

            elif lunes2 == "":
                lunes2 = paciente
                print(f"Turno reservado para {paciente} correctamente.")

            elif lunes3 == "":
                lunes3 = paciente
                print(f"Turno reservado para {paciente} correctamente.")

            elif lunes4 == "":
                lunes4 = paciente
                print(f"Turno reservado para {paciente} correctamente.")

            else:
                print("No hay turnos disponibles para el lunes.")

        else:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error: El paciente ya tiene un turno reservado para el martes.")

            elif martes1 == "":
                martes1 = paciente
                print(f"Turno reservado para {paciente} correctamente.")

            elif martes2 == "":
                martes2 = paciente
                print(f"Turno reservado para {paciente} correctamente.")

            elif martes3 == "":
                martes3 = paciente
                print(f"Turno reservado para {paciente} correctamente.")

            else:
                print("No hay turnos disponibles para el martes.")

    elif opcion == 2:
        dia = input("Seleccione el dia (1) Lunes, 2) Martes): ")

        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("Error: Ingrese un número válido para el día.")
            dia = input("Seleccione el dia (1) Lunes, 2) Martes): ")

        dia = int(dia)

        paciente = input("Ingrese el nombre del paciente: ")

        while not paciente.isalpha():
            print("Error: Nombre inválido.")
            paciente = input("Ingrese el nombre del paciente: ")

        if dia == 1:

            if paciente == lunes1:
                lunes1 = ""
                print(f"Turno de {paciente} cancelado correctamente.")

            elif paciente == lunes2:
                lunes2 = ""
                print(f"Turno de {paciente} cancelado correctamente.")

            elif paciente == lunes3:
                lunes3 = ""
                print(f"Turno de {paciente} cancelado correctamente.")

            elif paciente == lunes4:
                lunes4 = ""
                print(f"Turno de {paciente} cancelado correctamente.")

            else:
                print(f"No se encontró un turno reservado para {paciente} el lunes.")

        else:
            if paciente == martes1:
                martes1 = ""
                print(f"Turno de {paciente} cancelado correctamente.")

            elif paciente == martes2:
                martes2 = ""
                print(f"Turno de {paciente} cancelado correctamente.")

            elif paciente == martes3:
                martes3 = ""
                print(f"Turno de {paciente} cancelado correctamente.")

            else:
                print(f"No se encontró un turno reservado para {paciente} el martes.")

    elif opcion == 3:
        dia = input("Seleccione el dia (1) Lunes, 2) Martes): ")

        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("Error: Ingrese un número válido para el día.")
            dia = input("Seleccione el dia (1) Lunes, 2) Martes): ")

        dia = int(dia)

        if dia == 1:
            print("===== AGENDA DEL LUNES =====")

            if lunes1 == "":
                print(f"Turno 1: (libre)")
            else:
                print(f"Turno 1: {lunes1}")

            if lunes2 == "":
                print(f"Turno 2: (libre)")
            else:
                print(f"Turno 2: {lunes2}")

            if lunes3 == "":
                print(f"Turno 3: (libre)")
            else:
                print(f"Turno 3: {lunes3}")

            if lunes4 == "":
                print(f"Turno 4: (libre)")
            else:
                print(f"Turno 4: {lunes4}")

        else:
            print("===== AGENDA DEL MARTES =====")

            if martes1 == "":
                print(f"Turno 1: (libre)")
            else:
                print(f"Turno 1: {martes1}")

            if martes2 == "":
                print(f"Turno 2: (libre)")
            else:
                print(f"Turno 2: {martes2}")

            if martes3 == "":
                print(f"Turno 3: (libre)")
            else:
                print(f"Turno 3: {martes3}")

    elif opcion == 4:
        ocupados_lunes = 0

        if lunes1 != "":
            ocupados_lunes += 1

        if lunes2 != "":
            ocupados_lunes += 1

        if lunes3 != "":
            ocupados_lunes += 1

        if lunes4 != "":
            ocupados_lunes += 1

        ocupados_martes = 0

        if martes1 != "":
            ocupados_martes += 1

        if martes2 != "":
            ocupados_martes += 1

        if martes3 != "":
            ocupados_martes += 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print()
        print("===== RESUMEN GENERAL DE TURNOS =====")
        print(f"Lunes: {ocupados_lunes}")
        print(f"Turnos disponibles el lunes: {disponibles_lunes}")
        print(f"Martes: {ocupados_martes}")
        print(f"Turnos disponibles el martes: {disponibles_martes}")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos ocupados: Lunes")

        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos ocupados: Martes")

        else:
            print("Ambos días tienen la misma cantidad de turnos ocupados.")

    elif opcion == 5:
        print("Saliendo del programa.")
        break

#ejercicio 4
agente = input("Ingrese el nombre del agente: ")

while not agente.isalpha():
    print("Error: Nombre inválido.")
    agente = input("Ingrese el nombre del agente: ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

forzar_seguidas = 0

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:
    print()
    print("1. Forzar cerradura")
    print("2.Hackear panel")
    print("3.Descansar")

    opcion = input("Ingrese una opción (1-3): ")

    while not opcion.isdigit():
        print("Error: Ingrese un número válido para la opción.")
        opcion = input("Ingrese una opción (1-3): ")

    opcion = int(opcion)

    while opcion < 1 or opcion > 3:
        print("Error: Opción fuera de rango.")
        opcion = input("Ingrese una opción (1-3): ")

        while not opcion.isdigit():
            print("Error: Ingrese un número válido para la opción.")
            opcion = input("Ingrese una opción (1-3): ")

        opcion = int(opcion)


    if opcion == 1:

        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1

        if forzar_seguidas == 3:

            print("La cerradura se trabó")
            print("¡Alarma activada!")
            alarma = True

        else:

            if energia < 40:
                riesgo = input("Energía baja. Ingrese un número del 1 al 3: ")

                while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                    print("Error: Ingrese un número válido del 1 al 3.")
                    riesgo = input("Riesgo de Alarma.Ingrese un número del 1 al 3: ")

                riesgo = int(riesgo)

                if riesgo == 3:
                    alarma = True
                    print("¡Alarma activada!")

            if not alarma:
                cerraduras_abiertas += 1
                print("Cerradura forzada exitosamente.")


    elif opcion == 2:

        energia -= 10
        tiempo -= 3

        forzar_seguidas = 0

        print("Iniciando hackeo del panel...")

        for i in range(4):
            codigo_parcial += "A"
            print(f"Paso {i + 1} - Código:{codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Código completado. Cerradura abierta.")

        else:
            print("Código incompleto. Cerradura no abierta.")


    elif opcion == 3:

        forzar_seguidas = 0
        energia += 15

        if energia > 100:
            energia = 100

        tiempo -= 1

        if alarma:
            energia -= 10

        print("Descansando... Energía recuperada.")
        print(f"Energía actual: {energia}")


    if cerraduras_abiertas == 3:
        print()
        print("¡MISIÓN COMPLETADA! Todas las cerraduras abiertas.")

    elif alarma and tiempo <= 3:
        print()
        print("DERROTA. La alarma se activó y el tiempo se agotó.")

    elif energia <= 0 or tiempo <= 0:
        print()
        print("DERROTA. El agente se quedó sin energía/tiempo.")

#ejercicio 5

print("--- BIENVENIDO A LA ARENA ---")


nombre = input("Ingrese el nombre del gladiador: ")

while not nombre.isalpha():
    print("Error: Nombre inválido.")
    nombre = input("Ingrese el nombre del gladiador: ") 

vida_jugador = 100
vida_enemigo = 100  
pociones = 3

ataque_pesado = 15
ataque_enemigo = 12

turno_gladiador = True

print()
print("=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:
      if turno_gladiador:
          print()
          print("Elige acción:")
          print("1. Ataque Pesado")
          print("2. Ráfaga Veloz")
          print("3. Curar")

          opcion = input("Opción: ")
          while not opcion.isdigit():
               print("Error: Ingrese un número válido")
               print("Opción:")


          opcion = int(opcion)

          while opcion < 1 or opcion > 3:
               print("Error: Opción fuera de rango.")
               opcion = input("Opción: ")

               while not opcion.isdigit():
                    print("Error: Ingree un número válido.")
                    opcion = input("Opción: ")

          if opcion == 1:

              if vida_enemigo < 20:
                  daño = ataque_pesado * 1.5
                  vida_enemigo -= daño

                  print(f"¡Golpe Crítico! ¡Atacaste al enemigo por {daño:.1f} puntos de daño!")
              else:
                  daño = ataque_pesado
                  vida_enemigo -= daño

                  print(f"¡Atacaste al enemigo por {daño} puntos de daño!") 

          elif opcion == 2:

              print(">> ¡Inicias una ráfaga de golpes!")

              for i in range(3):
                  vida_enemigo -= 5
                  print("> Golpe conectado por 5 de daño")

          elif opcion == 3:
               if pociones > 0:

                   vida_jugador += 30

                   if vida_jugador > 100:
                       vida_jugador = 100

                   pociones -=1
                   print("¡Te has curado 30 puntos de vida!")

               else: 
                   print("¡No te quedan pociones!")

          turno_gladiador = False

      else: 
           if vida_enemigo > 0:
               vida_jugador -= ataque_enemigo

               print()
               print(f"¡El enemigo te atacó por {ataque_enemigo} puntos de daño!")

           turno_gladiador = True

print ()

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")

elif vida_jugador <= 0:
    print("DERROTA. Has caído en combate.")
