import tkinter as tk
import subprocess
import sys


def ejecutar_demo():

    subprocess.Popen(
        [
            sys.executable,
            "demo.py"
        ]
    )


def ejecutar_main():

    subprocess.Popen(
        [
            sys.executable,
            "main.py"
        ]
    )


def cerrar():

    ventana.destroy()



ventana = tk.Tk()

ventana.title(
    "Air Piano Hero"
)

ventana.geometry(
    "400x300"
)


titulo = tk.Label(
    ventana,
    text="Air Piano Hero",
    font=(
        "Arial",
        22,
        "bold"
    )
)

titulo.pack(
    pady=30
)



btn_demo = tk.Button(
    ventana,
    text="▶ Ejecutar Demo",
    width=25,
    height=2,
    command=ejecutar_demo
)

btn_demo.pack(
    pady=10
)



btn_main = tk.Button(
    ventana,
    text="▶ Ejecutar Air Piano",
    width=25,
    height=2,
    command=ejecutar_main
)

btn_main.pack(
    pady=10
)



btn_exit = tk.Button(
    ventana,
    text="Salir",
    width=25,
    height=2,
    command=cerrar
)

btn_exit.pack(
    pady=10
)



ventana.mainloop()
