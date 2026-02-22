import string
import secrets

def construir_pool(us_mayus, us_minus, us_nums, us_simbolos, evitar_confusos):
    """Construye el conjunto de caracteres permitidos según las opciones del usuario."""
    
    simbolos_confusos = "{}[]()/\\'\"`~,;:."
    
    pool = ""
    if us_mayus:
        pool += string.ascii_uppercase
    if us_minus:
        pool += string.ascii_lowercase
    if us_nums:
        pool += string.digits
    if us_simbolos:
        pool += string.punctuation
    
    if evitar_confusos:
        pool = ''.join(c for c in pool if c not in simbolos_confusos)
    
    return pool


def generar_password(longitud: int, pool: str) -> str:
    """Genera una contraseña segura garantizando variedad."""
    
    if longitud < 1:
        raise ValueError("La longitud debe ser mayor a 0.")
    
    return ''.join(secrets.choice(pool) for _ in range(longitud))


def pedir_opcion(msg: str) -> bool:
    """Pregunta algo al usuario y devuelve True/False."""
    return input(msg + " (s/n): ").strip().lower() == "s"


def ejecutar_programa():
    print("\n--- Generador de Contraseñas V3 ---\n")

    try:
        longitud = int(input("Ingrese la longitud deseada: "))
        if longitud < 8:
            print(" Aviso: Para seguridad se recomienda 12 o más caracteres.\n")

    except ValueError:
        print("Error: Ingrese un número válido.\n")
        return
    
    # Opciones del usuario
    print("\nSeleccione qué tipos de caracteres incluir:")
    us_mayus = pedir_opcion(" ¿Incluir MAYÚSCULAS?")
    us_minus = pedir_opcion(" ¿Incluir minúsculas?")
    us_nums = pedir_opcion(" ¿Incluir números?")
    us_simbolos = pedir_opcion(" ¿Incluir símbolos especiales?")
    
    evitar_confusos = pedir_opcion("\n ¿Evitar caracteres confusos ( {}[]()/\\'\"`~,;:. )?")

    pool = construir_pool(us_mayus, us_minus, us_nums, us_simbolos, evitar_confusos)

    if not pool:
        print("\nError: Debe seleccionar al menos un tipo de carácter.\n")
        return

    password = generar_password(longitud, pool)

    print("\n=== CONTRASEÑA GENERADA ===")
    print(password)
    print("============================\n")


if __name__ == "__main__":
    ejecutar_programa()
