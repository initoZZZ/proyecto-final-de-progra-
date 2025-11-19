import tkinter as tk
from tkinter import messagebox
from model_ml.servicio_modelo import ModeloFarming

class InterfazApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Predicción de Cultivos - Smart Farming")
        self.root.geometry("400x500")

        self.modelo = ModeloFarming()

        # Título
        tk.Label(root, text="Ingrese los datos del suelo y clima", font=("Helvetica", 14, "bold")).pack(pady=10)

        # Campos de entrada (Labels y Entries)
        self.entries = {}
        campos = ['Nitrogeno (N)', 'Fosforo (P)', 'Potasio (K)', 
                  'Temperatura', 'Humedad', 'pH', 'Lluvia (mm)']
        
        # Nombres internos para mapear luego
        self.keys = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']

        for i, campo in enumerate(campos):
            frame = tk.Frame(root)
            frame.pack(pady=5)
            tk.Label(frame, text=campo, width=15, anchor='e').pack(side=tk.LEFT)
            entry = tk.Entry(frame)
            entry.pack(side=tk.LEFT)
            self.entries[self.keys[i]] = entry

        # Botón Predecir
        btn_predict = tk.Button(root, text="Predecir Cultivo Ideal", command=self.hacer_prediccion, bg="#4CAF50", fg="white", font=("Arial", 12))
        btn_predict.pack(pady=20)

        # Etiqueta de Resultado
        self.lbl_resultado = tk.Label(root, text="Resultado: ---", font=("Helvetica", 16, "bold"), fg="blue")
        self.lbl_resultado.pack(pady=10)

    def hacer_prediccion(self):
        try:
            # Recolectar datos básicos de la UI
            valores_ui = []
            for key in self.keys:
                val = float(self.entries[key].get())
                valores_ui.append(val)

            # --- TRUCO PARA RELLENAR LOS DATOS FALTANTES ---
            # El modelo espera 22 columnas. La UI solo pidió 7.
            # Rellenaremos las otras 15 con ceros o valores promedio fijos para que no falle.
            # (En un proyecto real, pedirías todos los datos).
            datos_extra = [0] * 15 # 15 ceros para completar las 22 columnas
            
            datos_completos = valores_ui + datos_extra

            # Llamar al servicio
            prediccion = self.modelo.predecir(datos_completos)

            # Mostrar resultado
            self.lbl_resultado.config(text=f"Cultivo Recomendado:\n{prediccion.upper()}")

        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese solo valores numéricos válidos.")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {str(e)}")