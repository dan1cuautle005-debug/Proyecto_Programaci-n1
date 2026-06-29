# Quiz de Geografía Mundial

## Descripción
Proyecto final de programación sobre interfaces gráficas. Consiste en un juego interactivo de trivia donde el usuario pone a prueba sus conocimientos sobre capitales, ríos y montañas del mundo.

## Características técnicas
* **Interfaz:** Desarrollada en Python con la librería `tkinter`.
* **Sistema de juego:** * Selección aleatoria de 5 preguntas desde un archivo `preguntas.txt`.
    * Límite de 5 segundos por pregunta.
    * Sistema de 5 vidas; el juego descuenta una vida por fallo o por tiempo agotado.
* **Resultados:** Al finalizar, el programa muestra el puntaje total y el tiempo transcurrido utilizando `time.time()`.
<img width="364" height="176" alt="Captura de pantalla 2026-06-29 165416" src="https://github.com/user-attachments/assets/fc74295d-884b-4c65-8306-4d734ed2acce" />

## Cómo ejecutar el programa
1. Asegúrate de tener instalado Python en tu computadora.
2. Descarga el archivo `main.py` y `preguntas.txt` en una misma carpeta.
3. Abre una terminal en esa ubicación.
4. Ejecuta el siguiente comando:
   ```bash
   python main.py
