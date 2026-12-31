import os 
DB_ARCHIVO = "usuarios.txt" 

def registrar_usuario(usuario, contrasena):
    if not usuario or not contrasena:
        return False, "usuario o contraseña vacia"
    
    if  os.path.exists(DB_ARCHIVO):
        with open(DB_ARCHIVO, "r") as f:
            for linea in f: 
                datos = linea.strip().split(",")
                if datos [0] == usuario:
                    return False, "El usuario ya existe"
    with open(DB_ARCHIVO, "a") as f:
        f.write(f"{usuario}, {contrasena}\n")
    return True, "Usuario registrado exitosamente"

def verificar_usuario(usuario, contrasena):
    if not os.path.exists(DB_ARCHIVO):
        return False
    with open (DB_ARCHIVO, "r") as f:
        for linea in f:
            partes = linea.strip().split(",")
            if len(partes)==2:
                u, c = partes
                if u==usuario and c==contrasena:
                    return True
    return False

