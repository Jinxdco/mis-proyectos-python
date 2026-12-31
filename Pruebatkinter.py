import tkinter as tk #importamos la libreria de tkinter

#crear una ventana principal


def cambiar_texto(): 
    #esta funcion se ejecuta cuando hacemos clic en el boton
    #usamos .config() para que las funciones del label que ya fue creado 
    etiqueta.config(text="presionaste el boton",fg="green") #cambiamos el texto del label
ventana = tk.Tk()
ventana.title("Mi Ventana en tkinter") #titulo de la ventana
ventana.geometry("400x300") #tamaño de la ventana



#2. Crear etiqueta (label) para mostrar texto
#le decimos que pretnezca a ventana y le damos el texto que queremos mostrar y el tipo de letra
etiqueta = tk.Label(ventana, text="¡Hola, Mundo de Tkinter!", font=("Arial", 16))

#3 colocar el label en ventana  usando un gestor llamado pack

etiqueta.pack(pady=20) #pady es para agregar espacio vertical


#CREAMOR UN BOTON PARA EL PARAMETRO "command" LE DECIMOS QUE FUNCIONE AL EJECUTAR 
buton = tk.Button(ventana, text="Haz clic aquí", command=cambiar_texto) #cuando se haga clic en el boton se ejecuta la funcion cambiar_texto
buton.pack()

#INICIAR EL BLUCLE DE EVENTOS (SINO SE CIERRA AL INSTANTE )
ventana.mainloop()