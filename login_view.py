import tkinter as tk
import auth
from principal_view import ventanaPrincipal


class ventanaLogin(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("login")
        self.geometry("350x250")
        self.configure(bg="silver")

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_rowconfigure(4, weight=1) 

        self.crearWidget()

    


    def crearWidget(self):
        etiqueta = tk.Label(self, text="Username: ", bg="light blue")
        etiqueta.grid(row=0, column=0,sticky="e", padx=10, pady=10)

        self.cajatexto= tk.Entry (self)
        self.cajatexto.grid(row=0, column=1, sticky="W", padx=10, pady=10)

        self.cajatexto2 = tk.Entry(self, show="*")
        self.cajatexto2.grid(row=1, column=1, sticky="W", padx=10, pady=10)

        etiqueta_password = tk.Label(self, text="Password: ", bg="light blue")
        etiqueta_password.grid(row=1, column=0, padx=10, pady=10)

        boton = tk.Button(self, text="Log In", command=self.verificar_login)
        boton.grid(row=2, column=0, pady=10)

        boton2 = tk.Button(self, text="Registrarse", command=self.ejecutar_registro)
        boton2.grid(row=2,column=1, pady=10)

        self.etiqueta_mensaje = tk.Label(self, text="", bg="silver", font=("Arial", 12))
        self.etiqueta_mensaje.grid(row=3, column=0, columnspan=2, sticky="WE")



    def verificar_login(self):
        usuario_ingresado = self.cajatexto.get()
        contrasena_ingresada = self.cajatexto2.get()

        #USAMOS LA FUNCION DE AUTH.PY PARA VERIFICAR EL USUARIO Y CONTRASEÑA
        if auth.verificar_usuario(usuario_ingresado, contrasena_ingresada):
            self.etiqueta_mensaje.config(text="Ingreso exitoso", fg="green")

            ventanaPrincipal(self)

        else:
            self.etiqueta_mensaje.config(text="Nombre de usuario o contraseña ", fg="red")

    def ejecutar_registro(self):
        usuario_ingresado = self.cajatexto.get()
        contrasena_ingresada = self.cajatexto2.get() 

        exitoso, mensaje = auth.registrar_usuario(usuario_ingresado, contrasena_ingresada)
        if exitoso:  
            self.etiqueta_mensaje.config(text=mensaje, fg="green")
        else:
            self.etiqueta_mensaje.config(text=mensaje, fg="red")





