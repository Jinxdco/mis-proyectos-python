import tkinter as tk

ventana = tk.Tk ()
ventana.title("Login")
ventana.geometry("300x200")
ventana.configure(bg="beige") 

ventana.grid_columnconfigure(0,weight=1)
ventana.grid_columnconfigure(1,weight=1)
ventana.grid_columnconfigure(2,weight=1)


ventana.grid_rowconfigure(0, weight=1)
ventana.grid_rowconfigure(1, weight=1)
ventana.grid_rowconfigure(2, weight=1)



etiqueta = tk.Label(ventana, text= "Username")
etiqueta.grid (row=0, column=0)

etiqueta2 = tk.Label(ventana, text= "Etiqueta")
etiqueta2.grid (row=3, column=0, columnspan=3, sticky="we")

cajatexto=tk.Entry(ventana)
cajatexto.grid(row=0, column=1 )


etiqueta1 = tk.Label(ventana, text= "Password")
etiqueta1.grid (row=1, column=0)

cajatexto=tk.Entry(ventana)
cajatexto.grid(row=1, column=1 )

boton = tk.Button(ventana, text = "Log in ")
boton.grid(row=2, column=0)

boton1 = tk.Button(ventana, text = "sign up ")
boton1.grid(row=2, column=1)



ventana.mainloop() 