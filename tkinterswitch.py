import tkinter as tk

def cambiar_estado():
    etiqueta.config(text="Estado: Encendido", fg="green")

def cambiar_estado2():
    etiqueta.config(text="Estado: Apagado", fg="red") 
  
ventana = tk.Tk()
ventana.title("SWITCH")
ventana.geometry("500x400")

etiqueta = tk.Label(ventana, text="Estado: Apagado", font=("Arial", 16))
etiqueta.pack() 

buton = tk.Button(ventana, text="Encender", command=cambiar_estado , bg="green", fg="skyblue")
buton.pack(pady=20)

buton2 = tk.Button(ventana, text="Apagar", command=cambiar_estado2)
buton2.pack(pady=20)


ventana.mainloop()