import tkinter as tk
class ventanaPrincipal(tk.Toplevel):


    def __init__(self, ventana_padre):
        super().__init__(ventana_padre)
        self.title("panel principal")
        self.geometry("400x300")
        self.configure(bg="sky blue")
    
        #MENSAJE DE BIENVENIDA 
        tk.Label(self, text="Bienvenido al Sistema!" , bg="light green", font=("Atrial",12)).pack(pady=50)


        
