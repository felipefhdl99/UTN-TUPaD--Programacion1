# Ejercicio 1

total_sin_descuentos = 0
total_con_descuentos = 0
ahorro_total = 0
while True:
    nombre = input("Ingresar nombre del cliente: ")
    if nombre.isalpha():
        break
    print("Asegurarse de introducir un nombre. ")

while True:
    numero = input("Ingresar numero de productos: ")
    if numero.isdigit() and int(numero) > 0:
        numero = int(numero)
        break
    print("Asegurese de introducir un numero entero positivo.")

for i in range(numero):
    print(f"======== Producto N°{i + 1} ========")
    while True:
        precio = input("Ingresar precio: ")
        if precio.isdigit() and int(precio) > 0:
            precio = int(precio)
            break
        print("Asegurarse de haber ingresado un numero entero. ")
    while True:
        tiene_descuento = input("Ingresar si tiene descuento (s/n): ")
        if tiene_descuento.lower() in ["s", "n"]:
            break
        print("Asegurarse de haber ingresado s, S, n o N. ")
    if tiene_descuento == "s":
        precio_con_descuento = precio * 0.9
        total_con_descuentos += precio_con_descuento
        ahorro_total += precio - precio_con_descuento
    else:
        total_con_descuentos += precio
    total_sin_descuentos += precio

promedio_por_producto = total_con_descuentos / numero
print(f"Total con descuentos: {total_con_descuentos}")
print(f"Total sin descuentos: {total_sin_descuentos}")
print(f"Ahorro total: {ahorro_total:.2f}")
print(f"Promedio por producto: {promedio_por_producto:.2f}")

# Ejercicio 2
intentos = 0
for i in range(3):
    usuario = input(f"Intento {i + 1}/3 - Usuario: ")
    clave = input("Clave: ")
    if usuario == "alumno" and clave == "python123":
        print("Acceso concedido. ")
        ingreso_correcto = True
        break
    else:
        print("Error: credenciales inválidas. ")
    intentos += 1
    if intentos == 3:
        ingreso_correcto = False
        print("Cuenta bloqueada")

while True and ingreso_correcto:
    print("1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
    opcion = input("Opción: ")
    if opcion.isdigit() and int(opcion) > 0 and int(opcion) < 5:
        opcion = int(opcion)
        match opcion:
            case 1:
                print("Inscripto")
            case 2:
                nueva_clave = input("Ingrese nueva clave: ")
                if len(nueva_clave) < 6:
                    print("Error: mínimo 6 caracteres. ")
            case 3:
                print("Dale segui asi! ")
            case 4:
                break
    else:
        print("Error: ingrese un número válido.")

# Ejercicio 3
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""
login = False
while not login:
    operador = input("Ingrese el nombre del operador: ")
    if not operador.isalpha():
        continue
    else:
        login = True
        break
while True:
    print(
        "=======================================",
        "1. Reservar turno",
        "2. Cancelar turno (por nombre)",
        "3. Ver agenda del día",
        "4. Ver resumen general",
        "5. Cerrar sistema",
        sep="\n",
    )
    opcion = input("Ingrese una opcion: ")
    if not opcion.isdigit():
        print("Error: ingrese un número válido. ")
        continue
    elif opcion.isdigit() and not 0 < int(opcion) < 6:
        print("Error: opción fuera de rango. ")
        continue
    opcion = int(opcion)
    match opcion:
        case 1:
            print("Elegiste la opcion 1")
            dia: str | int | None = None
            paciente: str | None = None
            while dia is None or not dia.isdigit() or not 0 < int(dia) < 3:
                dia = input("Elegir día (1=Lunes, 2=Martes): ")
            dia = int(dia)
            while (
                (paciente is None or not paciente.isalpha())
                and (
                    dia == 1
                    and not (
                        paciente == lunes1
                        or paciente == lunes2
                        or paciente == lunes3
                        or paciente == lunes4
                    )
                )
                or (
                    dia == 2
                    and not (
                        paciente == martes1
                        or paciente == martes2
                        or paciente == martes3
                    )
                )
            ):
                paciente = input("Paciente: ")
                if dia == 1 and (
                    paciente == lunes1
                    or paciente == lunes2
                    or paciente == lunes3
                    or paciente == lunes4
                ):
                    print(f"{paciente} ya tiene asignado un turno para este dia. ")
                    asignar_turno = False
                    break
                elif dia == 2 and (
                    paciente == martes1 or paciente == martes2 or paciente == martes3
                ):
                    print(f"{paciente} ya tiene asignado un turno para este dia. ")
                    asignar_turno = False
                    break
                else:
                    asignar_turno = True
            if dia == 1 and asignar_turno:
                if not lunes1:
                    lunes1 = paciente
                    print(f"Se le asigno a {paciente} el primer turno del lunes. ")
                elif not lunes2:
                    lunes2 = paciente
                    print(f"Se le asigno a {paciente} el segundo turno del lunes. ")
                elif not lunes3:
                    lunes3 = paciente
                    print(f"Se le asigno a {paciente} el tercer turno del lunes. ")
                elif not lunes4:
                    lunes4 = paciente
                    print(f"Se le asigno a {paciente} el cuarto turno del lunes. ")
                else:
                    print(
                        "Disculpa todos los turnos se encuentran ocupados para el dia lunes. "
                    )
            elif dia == 2 and asignar_turno:
                if not martes1:
                    martes1 = paciente
                    print(f"Se le asigno a {paciente} el primer turno del lunes. ")
                elif not martes2:
                    martes2 = paciente
                    print(f"Se le asigno a {paciente} el segundo turno del martes. ")
                elif not martes3:
                    martes3 = paciente
                    print(f"Se le asigno a {paciente} el tercer turno del miercoles. ")
                else:
                    print(
                        "Disculpa todos los turnos se encuentran ocupados para el dia martes. "
                    )
        case 2:
            print("Cancelar turno.")
            dia: str | int | None = None
            paciente: str | None = None
            while dia is None or not dia.isdigit() or not 0 < int(dia) < 3:
                dia = input("Elegir día (1=Lunes, 2=Martes): ")
            dia = int(dia)
            while (
                (paciente is None or not paciente.isalpha())
                and (
                    dia == 1
                    and not (
                        paciente == lunes1
                        or paciente == lunes2
                        or paciente == lunes3
                        or paciente == lunes4
                    )
                )
                or (
                    dia == 2
                    and not (
                        paciente == martes1
                        or paciente == martes2
                        or paciente == martes3
                    )
                )
            ):
                paciente = input("Paciente: ")
                if dia == 1 and not (
                    paciente == lunes1
                    or paciente == lunes2
                    or paciente == lunes3
                    or paciente == lunes4
                ):
                    print(f"{paciente} no tiene asignado un turno para este dia. ")
                    cancelar_turno = False
                    break
                elif dia == 2 and not (
                    paciente == martes1 or paciente == martes2 or paciente == martes3
                ):
                    print(f"{paciente} no tiene asignado un turno para este dia. ")
                    cancelar_turno = False
                    break
                else:
                    cancelar_turno = True
                    if dia == 1:
                        if paciente == lunes1:
                            lunes1 = ""
                        elif paciente == lunes2:
                            lunes2 = ""
                        elif paciente == lunes3:
                            lunes3 = ""
                        elif paciente == lunes4:
                            lunes4 = ""
                        else:
                            print(f"No se encontro turno para {paciente} el dia lunes")
                    elif dia == 2:
                        if paciente == martes1:
                            martes1 = ""
                        elif paciente == martes2:
                            martes2 = ""
                        elif paciente == martes3:
                            martes3 = ""
                        else:
                            print(f"No se encontro turno para {paciente} el dia martes")
        case 3:
            print("Agenda del dia")
            dia: str | int | None = None
            while dia is None or not dia.isdigit() or not 0 < int(dia) < 3:
                dia = input("Elegir día (1=Lunes, 2=Martes): ")
            dia = int(dia)
            if dia == 1:
                print("Turnos dia lunes: ")
                print(f"Turno 1: {lunes1 if lunes1 else "(libre)"}")
                print(f"Turno 2: {lunes2 if lunes2 else "(libre)"}")
                print(f"Turno 3: {lunes3 if lunes3 else "(libre)"}")
                print(f"Turno 4: {lunes4 if lunes4 else "(libre)"}")
            elif dia == 2:
                print("Turnos dia martes: ")
                print(f"Turno 1: {martes1 if martes1 else "(libre)"}")
                print(f"Turno 2: {martes2 if martes2 else "(libre)"}")
                print(f"Turno 3: {martes3 if martes3 else "(libre)"}")

        case 4:
            print("Resumen general:")
            score_lunes = bool(lunes1) + bool(lunes2) + bool(lunes3) + bool(lunes4)
            score_martes = bool(martes1) + bool(martes2) + bool(martes3)
            print("Lunes: ")
            print(f"- Turnos ocupados: {score_lunes}")
            print(f"- Turnos disponibles: {4-score_lunes}")
            print("Martes: ")
            print(f"- Turnos ocupados: {score_martes}")
            print(f"- Turnos disponibles: {3-score_martes}")
            dia_ganador = (
                "Lunes"
                if score_lunes > score_martes
                else "Martes" if score_lunes < score_martes else "Empate"
            )
            print(f"Dia con mas turnos: {dia_ganador}")

        case 5:
            print("Cerrando sistema...")
            break

# Ejercicio 4
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

spam = 0

nombre_agente: str | None = None
while nombre_agente is None or not nombre_agente.isalpha():
    nombre_agente = input("Ingrese el nombre del agente: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    opcion: str | int | None = None
    print(
        "=======================================",
        "1. Frozar cerradura",
        "2. Hackear panel",
        "3. Descansar",
        sep="\n",
    )
    while opcion is None or not opcion.isdigit() or not 0 < int(opcion) < 4:
        opcion = input("Eliga la siguiente accion: ")
    opcion = int(opcion)
    match opcion:
        case 1:
            energia -= 20
            tiempo -= 2
            spam += 1
            if spam >= 3:
                alarma = True
                print("Se activo la alarma por spam! ")
            elif energia < 40:
                num: str | int | None = None
                while num is None or not num.isdigit() or not 0 < int(num) < 4:
                    num = input("Ingrese un numero. ")
                num = int(num)
                if num == 3:
                    print("Se activo la alarma! ")
                    alarma = True
                else:
                    print("Se abrio una cerradura")
                    cerraduras_abiertas += 1
            else:
                print("Se abrio una cerradura")
                cerraduras_abiertas += 1
        case 2:
            energia -= 10
            tiempo -= 3
            spam = 0
            for paso in range(4):
                codigo_parcial += "A"
                print(f"Codigo parcial: {codigo_parcial}")
                if len(codigo_parcial) >= 8:
                    print("Se abrio una cerradura")
                    cerraduras_abiertas += 1
                    codigo_parcial = ""
        case 3:
            spam = 0
            energia = min(energia + 15, 100)
            tiempo -= 1
            energia = energia - 10 if alarma else energia
    if alarma and tiempo <= 3:
        print("Se bloqueo el sistema, perdiste.")
        break
    elif cerraduras_abiertas >= 3:
        print("Abriste mas de 3 cerraduras, ganaste. ")
        break
    elif energia <= 0 or tiempo <= 0:
        print("Te quedaste sin tiempo o energia, perdiste. ")
        break
    else:
        print(f"Energia: {energia}")
        print(f"Tiempo: {tiempo}")
        print(f"Cerraduras Abiertas: {cerraduras_abiertas}")
        print(
            f"{"La alarma se encuentra activada. " if alarma else "No se ha activado al alarma aun. "}"
        )


# Ejercicio 5
print("--- BIENVENIDO A LA ARENA ---  ")
nombre: str
vida_jugador: int = 100
vida_enemigo: int = 100
pociones: int = 3
dano_base_gladiador: int = 15
multiplicador: float = 1.5
dano_base_enemigo: int = 12
turno_gladiador: bool = True


nombre: str | None = None
while nombre is None or not nombre.isalpha():
    nombre = input("Ingrese el nombre del gladiador: ")
    if not nombre.isalpha():
        print("Error: Solo se permiten letras. ")
print("=== INICIO DEL COMBATE ===")
while vida_enemigo > 0 and vida_jugador > 0:
    print(
        f"{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}"
    )
    if turno_gladiador:
        opcion: str | int | None = None
        print(
            "=== NUEVO TURNO ===",
            "Elige acción: ",
            "1. Ataque Pesado",
            "2. Ráfaga Veloz",
            "3. Curar",
            sep="\n",
        )
        while opcion is None or not opcion.isdigit() or not 0 < int(opcion) < 4:
            opcion = input("Opción: ")
            if not opcion.isdigit() or not 0 < int(opcion) < 4:
                print("Error: Ingrese un número válido")
        opcion = int(opcion)
        match opcion:
            case 1:
                dano_final = 0
                if vida_enemigo < 20:
                    dano_final = int(dano_base_gladiador * multiplicador)
                else:
                    dano_final = dano_base_gladiador
                vida_enemigo -= dano_final
                print(f"¡Atacaste al enemigo por {dano_final} puntos de daño!")
            case 2:
                print(">> ¡Inicias una ráfaga de golpes! ")
                for i in range(3):
                    print(" > Golpe conectado por 5 de daño")
                    vida_enemigo -= 5
            case 3:
                if pociones > 0:
                    vida_jugador += 30
                    pociones -= 1
                else:
                    print("¡No quedan pociones!")
    else:
        print(">> ¡El enemigo te atacó por 12 puntos de daño!")
        vida_jugador -= dano_base_enemigo
    turno_gladiador = not turno_gladiador

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla. ")
elif vida_jugador <= 0:
    print("DERROTA. Has caído en combate. ")
