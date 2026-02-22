import string
import random

logitud =  int(input("Ingrese la longitud de la contraseña: "))

caracteres = string.ascii_letters + string.digits + string.punctuation
contraseña = ''.join(random.choice(caracteres) for i in range(logitud))
print("Contraseña generada:", contraseña)
# --------------------------------------------