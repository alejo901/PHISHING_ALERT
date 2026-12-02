
from phishing import analizar_url


def mostrar_phishing():
    print("\n--- ¿QUE ES EL PHISHING? ---")
    print("""
El phishing es un tipo de fraude digital en el que
los delincuentes se hacen pasar por empresas,
bancos o personas conocidas para engañar a los usuarios.

Su objetivo puede ser robar informacion personal,
datos bancarios o contraseñas.

Por ejemplo, pueden enviar un correo falso diciendo
que una cuenta sera bloqueada y pidiendo entrar
a un enlace para solucionar el supuesto problema.

RECOMENDACION:
No abras enlaces sospechosos ni compartas tus
datos personales en paginas desconocidas.
""")


def mostrar_ejemplos():
    print("\n--- EJEMPLOS DE CORREOS FRAUDULENTOS ---")

    print("""
EJEMPLO 1: SUPUESTO BLOQUEO DE CUENTA

Remitente: seguridad@banco-verificacion.com
Asunto: Su cuenta sera bloqueada

Mensaje:

Estimado usuario:

Hemos detectado actividad sospechosa en su cuenta.
Para evitar el bloqueo, ingrese inmediatamente
al siguiente enlace y actualice sus datos:

http://banco-seguridad-falso.com

Atentamente,
Departamento de Seguridad.
""")

    print("\n--- ANALISIS DEL CORREO ---")
    print("""
¿Por que es sospechoso?

1. El remitente utiliza un dominio desconocido.
2. El mensaje genera miedo y urgencia.
3. Solicita ingresar a un enlace sospechoso.
4. Pide actualizar informacion personal.

RECOMENDACION:
No ingreses al enlace. Comunicate directamente
con tu banco a traves de sus canales oficiales.
""")


def analizar_enlace():
    print("\n--- ANALIZADOR DE ENLACES SOSPECHOSOS ---")

    enlace = input("\nIntroduce el enlace que deseas analizar: ")
    resultado = analizar_url(enlace)

    if not resultado["valido"]:
        print(f"\n{resultado['error']}")
        return

    print("\n--- RESULTADO DEL ANALISIS ---")
    print(f"Dominio analizado: {resultado['dominio']}")

    if resultado["alertas"]:
        print("\nSe encontraron las siguientes señales de alerta:")

        for alerta in resultado["alertas"]:
            print(f"- {alerta}")

        print("\nRESULTADO: ENLACE CON POSIBLES SEÑALES DE RIESGO.")
    else:
        print("\nNo se encontraron las señales de alerta evaluadas.")
        print("Esto no garantiza que el enlace sea seguro.")

    print("""
RECOMENDACION:
No ingreses informacion personal ni contraseñas
en paginas que no hayas verificado.
""")


def mostrar_riesgos():
    print("\n--- RIESGOS Y MEDIDAS DE PROTECCION ---")

    print("""
RIESGOS DEL PHISHING:

1. ROBO DE IDENTIDAD
Los delincuentes pueden obtener informacion personal
para hacerse pasar por otra persona.

2. FRAUDE FINANCIERO
Pueden robar datos bancarios y realizar
transacciones sin autorizacion.

3. ROBO DE CONTRASEÑAS
Pueden obtener las credenciales de acceso
a correos electronicos y redes sociales.

4. PERDIDA DE INFORMACION
Los ataques pueden permitir el acceso
a documentos y archivos personales.

5. SUPLANTACION DE EMPRESAS
Los delincuentes pueden hacerse pasar por
organizaciones reconocidas para engañar usuarios.

MEDIDAS DE PROTECCION:

1. Verificar el remitente de los correos.
2. No abrir enlaces de procedencia desconocida.
3. No compartir contraseñas ni datos bancarios.
4. Utilizar contraseñas seguras y diferentes.
5. Activar la autenticacion de dos factores.
6. Mantener actualizado el sistema operativo.
7. Utilizar antivirus y herramientas de seguridad.

RECOMENDACION FINAL:

Mantente alerta ante mensajes sospechosos.
Antes de proporcionar informacion personal,
verifica siempre que el sitio web sea oficial.
""")


def mostrar_menu():
    print("\n" + "=" * 45)
    print("              PHISHING ALERT")
    print("     Simulador educativo de amenazas digitales")
    print("=" * 45)

    print("\nMENU PRINCIPAL")
    print("1. ¿Que es el phishing?")
    print("2. Ejemplos de correos fraudulentos")
    print("3. Analizar enlaces sospechosos")
    print("4. Riesgos y medidas de proteccion")
    print("5. Salir")

    return input("\nSelecciona una opcion: ")


def main():
    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            mostrar_phishing()
        elif opcion == "2":
            mostrar_ejemplos()
        elif opcion == "3":
            analizar_enlace()
        elif opcion == "4":
            mostrar_riesgos()
        elif opcion == "5":
            print("\nGracias por utilizar PHISHING ALERT.")
            print("Protege tu informacion y navega de forma segura.")
            break
        else:
            print("\nOpcion no valida. Intenta nuevamente.")

        if opcion in ["1", "2", "3", "4"]:
            input("\nPresiona ENTER para regresar al menu principal.")


if __name__ == "__main__":
    main()
