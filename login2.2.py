import tkinter as tk 
from tkinter import messagebox

def open_new_window():
    window_second = tk.Toplevel(ventana)
    window_second.title("panel principal")
    window_second.geometry("400x300")
    ventana.configure(bg="sky blue")


    tk.Label(window_second, text="Bienvenido al Sistema!" , bg="light green", font=("Atrial",12)).pack(pady=50)

def login():
    user_input = cajatexto.get()
    password_input = cajatexto2.get()

    if user_input == "Admin" and password_input == "1234":
        etiqueta_mensaje.config(text="Igreso exitoso", fg="green")
        messagebox.showinfo("Login Correcto", "Bienvenido al Sistema!")
        open_new_window()

    else:
        messagebox.showerror("Login Incorrecto", "Nombre de usuario o contraseña incorrectos")
  
def toggle_password_visibility():
    if cajatexto2.cget("show") == "":
        cajatexto2.config(show="*")
        boton_toggle.config(text="Mostrar Contraseña")
    else:
        cajatexto2.config(show="")
        boton_toggle.config(text="Ocultar Contraseña")  



#persistencia de Datos en pyhton. investigar terminos y ejemplos, tambien el uso del self en python, diferecias entre flask y django 

ventana = tk.Tk()
ventana.title("login")
ventana.geometry("350x250")
ventana.configure (bg="silver")

ventana.grid_columnconfigure(0, weight=1)
ventana.grid_columnconfigure(1, weight=1)
ventana.grid_rowconfigure(0, weight=1)
ventana.grid_rowconfigure(1, weight=1)
ventana.grid_rowconfigure(2, weight=1)
ventana.grid_rowconfigure(3, weight=1)
ventana.grid_rowconfigure(4, weight=1)


etiqueta = tk.Label(ventana, text="Username: ", bg="light blue")
etiqueta.grid(row=0, column=0,sticky="e", padx=10, pady=10)


cajatexto= tk.Entry (ventana)
cajatexto.grid(row=0, column=1, sticky="W", padx=10, pady=10)


cajatexto2 = tk.Entry(ventana, show="*")
cajatexto2.grid(row=1, column=1, sticky="W", padx=10, pady=10)

etiqueta_password = tk.Label(ventana, text="Password: ", bg="light blue")
etiqueta_password.grid(row=1, column=0, padx=10, pady=10)

boton = tk.Button(ventana, text="Log In", command=login)
boton.grid(row=2, column=0, pady=10)

boton2 = tk.Button(ventana, text="Registrarse")
boton2.grid(row=2,column=1, pady=10)

etiqueta_mensaje = tk.Label(ventana, text="", bg="silver", font=("Arial", 12))
etiqueta_mensaje.grid(row=3, column=0, columnspan=2, sticky="WE")

boton_toggle = tk.Button(ventana, text="Mostrar Contraseña", command=toggle_password_visibility)
boton_toggle.grid(row=4, column=0, columnspan=2, pady=10)



ventana.mainloop()