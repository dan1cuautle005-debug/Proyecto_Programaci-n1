#Autor: Daniel Cuautle Varela
#Descripción: Este código es una aplicación de Quiz de Geografía Mundial construida con la librería tkinter. Su función principal es permitir que un usuario responda preguntas de trivia bajo ciertas condiciones de tiempo y vidas.
import tkinter as tk
from tkinter import ttk, messagebox
import time
import random

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz de Geografía")
        self.preguntas = self.cargar_preguntas("preguntas.txt")
        
        if not self.preguntas or len(self.preguntas) < 5:
            messagebox.showerror("Error", "Se necesitan al menos 5 preguntas en preguntas.txt")
            root.destroy()
            return

        self.seleccionadas = random.sample(self.preguntas, 5)
        self.indice = 0
        self.puntaje = 0
        self.vidas = 5
        self.tiempo_total_inicio = time.time()
        
        # Interfaz
        self.lbl_pregunta = tk.Label(root, text="", font=("Times New Roman", 12), fg="#0a0a0a")
        self.lbl_pregunta.pack(pady=20)
        
        self.combo = ttk.Combobox(root, state="readonly")
        self.combo.pack(pady=10)
        
        self.btn_responder = tk.Button(root, text="Responder", command=self.verificar)
        self.btn_responder.pack(pady=10)
        
        self.siguiente_pregunta()

    def cargar_preguntas(self, archivo):
        lista = []
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                for linea in f:
                    partes = linea.strip().split("|")
                    if len(partes) == 6:
                        lista.append(partes)
        except FileNotFoundError:
            return []
        return lista

    def siguiente_pregunta(self):
        if self.indice < 5 and self.vidas > 0:
            p = self.seleccionadas[self.indice]
            self.lbl_pregunta.config(text=p[0])
            self.combo['values'] = [p[1], p[2], p[3], p[4]]
            self.tiempo_pregunta_inicio = time.time()
        else:
            self.mostrar_resultados()

    def verificar(self):
        # Verificar tiempo (5 segundos)
        if time.time() - self.tiempo_pregunta_inicio > 5:
            self.vidas -= 1
            messagebox.showwarning("Tiempo", "Se acabó el tiempo")
        elif self.combo.get() == self.seleccionadas[self.indice][5]:
            self.puntaje += 1
        else:
            self.vidas -= 1
        
        self.indice += 1
        self.siguiente_pregunta()

    def mostrar_resultados(self):
        tiempo_total = round(time.time() - self.tiempo_total_inicio, 2)
        messagebox.showinfo("Resultados", f"Puntaje: {self.puntaje}\nTiempo total: {tiempo_total}s")
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()