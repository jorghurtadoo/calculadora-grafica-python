import tkinter as tk
calculadora = tk.Tk()
calculadora.title("calculadora")
calculadora.geometry("500x600")
calculadora.resizable(False, False)
calculadora.configure(bg="black")
entrada=tk.Entry(calculadora, font=("arial",25), border=5, bg="lightgreen", fg="#FFFFFF",justify="right")  
entrada.pack(fill="x",ipady=20, pady=25,padx=25)


framebotones = tk.Frame(calculadora, bd=2)
framebotones.pack(pady=10,padx=10)
vacio= ""
def click (valor):
    global vacio
    vacio += str(valor)
    entrada.delete(0, tk.END)
    entrada.insert(tk.END, vacio)

def borrar():
    global vacio
    vacio=""
    entrada.delete(0, tk.END)




def operaciones():
    global vacio
    try:
        resultado= str(eval(vacio))            #(eval(vacio)): convierte string en matemático real. 
        entrada.delete(0,tk.END)
        entrada.insert(tk.END, resultado)          #entrada.insert(tk.END, resultado): Pinta el resultado final en la pantalla (escribe el "5").
        vacio=resultado
    except:
        entrada.delete(0, tk.END)
        entrada.insert(tk.END, "error")
        vacio=""




botones=[
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["3","2","1","+"],
    ["c","0",".","-"]
]

for fila in range(4):
    for columna in range(4):
        impresion=botones[fila][columna]
        if impresion=="c":
            variable=borrar
            color="#F26E08"


        else:
            variable=lambda t=impresion: click(t)
            color = "gray"
        

        boton=tk.Button(framebotones, text=impresion, width=14, height=4, bg=color, fg="white", command=variable)
        boton.grid(row=fila, column=columna, padx=2, pady=3)

    tk.Button(
        framebotones, text="=", width=25, height=2, bg="gray", fg="white", font=("Arial",16), command=operaciones
    ).grid(row=4, column=0, columnspan=4, pady=0)

calculadora.mainloop()
