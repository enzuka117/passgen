# Generador de Contraseñas Seguras (V3)

Script de línea de comandos en Python para generar contraseñas seguras y personalizables, usando el módulo `secrets` para garantizar aleatoriedad criptográficamente segura.

## Características

- Longitud de contraseña definida por el usuario.
- Selección de tipos de caracteres a incluir:
  - Mayúsculas (`A-Z`)
  - Minúsculas (`a-z`)
  - Números (`0-9`)
  - Símbolos especiales (`string.punctuation`)
- Opción para excluir caracteres visualmente confusos: `{}[]()/\'"` ~,;:.`
- Generación mediante `secrets.choice()`, apto para contraseñas y tokens de uso real (no usa `random`, que no es seguro para criptografía).
- Validaciones básicas de entrada (longitud numérica, al menos un tipo de carácter seleccionado).

## Requisitos

- Python 3.6 o superior (no requiere librerías externas; usa solo `string` y `secrets`, ambas de la librería estándar).

## Instalación

No requiere instalación. Solo descarga el archivo `.py` y ejecútalo con Python.

```bash
python3 generador_contrasenas.py
```

## Uso

Al ejecutar el script, se te pedirá lo siguiente en orden:

1. **Longitud deseada** de la contraseña (número entero).
   - Si es menor a 8, se muestra una advertencia (pero se permite continuar).
2. **Tipos de caracteres** a incluir (responde `s` o `n` a cada pregunta):
   - ¿Incluir MAYÚSCULAS?
   - ¿Incluir minúsculas?
   - ¿Incluir números?
   - ¿Incluir símbolos especiales?
3. **Evitar caracteres confusos**: excluye símbolos como `{ } [ ] ( ) / \ ' " \` ~ , ; : .` que pueden confundirse visualmente (por ejemplo, `l`, `1`, `I`, `0`, `O` — nota: actualmente el filtro cubre símbolos, no letras/números ambiguos).

### Ejemplo de ejecución

```
--- Generador de Contraseñas V3 ---

Ingrese la longitud deseada: 16

Seleccione qué tipos de caracteres incluir:
 ¿Incluir MAYÚSCULAS? (s/n): s
 ¿Incluir minúsculas? (s/n): s
 ¿Incluir números? (s/n): s
 ¿Incluir símbolos especiales? (s/n): s

 ¿Evitar caracteres confusos ( {}[]()/\'"`~,;:. )? (s/n): s

=== CONTRASEÑA GENERADA ===
xR7!qT2@zW9#kP4m
============================
```

## Estructura del código

| Función | Descripción |
|---|---|
| `construir_pool(...)` | Arma el conjunto de caracteres disponibles según las opciones marcadas por el usuario, y filtra los símbolos confusos si se solicita. |
| `generar_password(longitud, pool)` | Genera la contraseña final eligiendo caracteres aleatorios del pool con `secrets.choice()`. |
| `pedir_opcion(msg)` | Función auxiliar que convierte una respuesta `s/n` del usuario en un booleano. |
| `ejecutar_programa()` | Orquesta el flujo completo: pide datos, valida, genera y muestra el resultado. |

## Notas y posibles mejoras futuras

- **Sin garantía de variedad real**: la función `generar_password` elige caracteres de todo el pool combinado, por lo que en teoría podría generar una contraseña que no incluya, por ejemplo, ningún símbolo aunque se haya seleccionado esa opción (poco probable con contraseñas largas, pero posible). Si se necesita garantizar al menos un carácter de cada tipo seleccionado, habría que ajustar la lógica de generación.
- **Caracteres confusos**: el filtro `simbolos_confusos` solo cubre símbolos de puntuación; no excluye letras/números ambiguos como `l`, `1`, `I`, `O`, `0`.
- La contraseña se imprime en texto plano en la terminal; si se va a usar en un entorno donde el historial de la terminal quede registrado, conviene tenerlo en cuenta.

## Licencia

Uso libre para fines personales o educativos.
