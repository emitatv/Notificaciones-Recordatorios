
import tkinter as tk                   
from tkinter import messagebox          
from tkcalendar import Calendar         
from winotify import Notification       
import json                              



recordatorios = []



def mostrar_fecha():
    
    
    fecha_elegida = cal.get_date()             
    texto_descripcion = descripcion.get()        


    recordatorios.append({"fecha": fecha_elegida, "descripcion": texto_descripcion})

    guardar_en_archivo()   


    resultado.config(text=f"{fecha_elegida}: {texto_descripcion}")


    lista_recordatorios.insert(tk.END, f"{fecha_elegida} - {texto_descripcion}")

   
    descripcion.delete(0, tk.END)


def eliminar_recordatorio():
   
    seleccion = lista_recordatorios.curselection()   

    if not seleccion:
        messagebox.showwarning("Atención", "Primero seleccioná un recordatorio de la lista.")
        return

    indice = seleccion[0]   

    lista_recordatorios.delete(indice)  
    recordatorios.pop(indice)            

    guardar_en_archivo()   


def notificar_seleccionado():
    
    seleccion = lista_recordatorios.curselection()

    if not seleccion:
        messagebox.showwarning("Atención", "Primero seleccioná un recordatorio de la lista.")
        return

    indice = seleccion[0]
    r = recordatorios[indice]   

    # Creamos el objeto de notificación con título y mensaje personalizados
    toast = Notification(app_id="App Emma", title="Recordatorio", msg=f"{r['fecha']}: {r['descripcion']}")
    toast.show()   # Esto es lo que efectivamente la muestra en Windows


def guardar_en_archivo():
    
    with open("recordatorios.json", "w") as archivo:   
        json.dump(recordatorios, archivo)               


def cargar_desde_archivo():
    
    try:
        with open("recordatorios.json", "r") as archivo:   
            return json.load(archivo)                        
    except FileNotFoundError:
        
        return []



ventana = tk.Tk()                 
ventana.title("App Emma")          
ventana.geometry("400x650")       


titulo = tk.Label(ventana, text="Recordatorios", font=("Arial", 20))
titulo.pack()   # pack() ubica el widget automáticamente, uno debajo del otro


cal = Calendar(ventana, selectmode="day", date_pattern="dd/mm/yyyy")
cal.pack(pady=20)   # pady=20 agrega espacio arriba y abajo del calendario


descripcion = tk.Entry(ventana, width=40)
descripcion.pack()


boton = tk.Button(ventana, text="Confirmar Fecha", command=mostrar_fecha)
boton.pack(pady=10)


resultado = tk.Label(ventana, text="")
resultado.pack()


lista_recordatorios = tk.Listbox(ventana, width=50, height=10)
lista_recordatorios.pack(pady=10)


boton_eliminar = tk.Button(ventana, text="Eliminar seleccionado", command=eliminar_recordatorio)
boton_eliminar.pack(pady=5)


boton_notificar = tk.Button(ventana, text="Notificar seleccionado", command=notificar_seleccionado)
boton_notificar.pack(pady=5)



recordatorios = cargar_desde_archivo()


for r in recordatorios:
    lista_recordatorios.insert(tk.END, f"{r['fecha']} - {r['descripcion']}")



ventana.mainloop()