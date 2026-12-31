import tkinter as tk 
from tkinter import messagebox



def open_window():
#crear una venta
    panel = tk.Toplevel(ventana)
    panel.title("Panel Principal ")
    panel.geometry("400x300")
    panel.configure(bg="sky blue")

#verificar entrada al panel principal 
def verify_login():
    user = entrada_user.get()
    pasword =entrada_password.get()

    if user == "admin" and pasword == "1234":
        messagebox.showinfo("LogIn Correcto", "Bienvenido")
        open_window()
    else: 
        messagebox.showerror("LogIn Incorrecto", "Usuario o Contraseña incorrecta")

#funcion para mostrar my password 
def view_password():
    if entrada_password.cget("show") == "*":
        entrada_password.config(show="")
    else:
        entrada_password.config(show="*")


ventana = tk.Tk ()
ventana.title("Login")
ventana.geometry("300x200")
ventana.configure(bg="silver") 

label_user =tk.Label(ventana, text = "username: ", font=("Arial", 12), bg="silver")

label_user.grid(row=1 , column=0, padx=10, pady=10)
entrada_user = tk.Entry(ventana)
entrada_user.grid(row=1, column=1, padx=10, pady=10)


#Contraseña 
label_password = tk.Label(ventana, text="Password ", font=("Arial", 12), bg="silver")
label_password.grid(row=2, column=0, padx=10, pady=10)


entrada_password = tk.Entry(ventana, show="*")
entrada_password.grid(row=2, column=1, padx=10, pady=10)


boton_ingresar = tk.Button(ventana, text="log in ", bg="silver",fg="black", font=("Arial", 12), command=verify_login)
boton_ingresar.grid(row=3, column=0, columnspan=2, pady=20)


boton_ver = tk.Button(ventana, text="Ver Contraseña", bg="silver", fg="black", font=("Arial", 12), command=view_password)
boton_ver.grid(row=2, column=2, padx=10, pady=10)

ventana.mainloop() 