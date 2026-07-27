import tkinter as tk
import subprocess
import sys
import os


proceso_actual = None


BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)



def revisar_proceso():

    global proceso_actual


    if proceso_actual is None:
        return


    # si terminó el programa
    if proceso_actual.poll() is not None:

        ventana.deiconify()

        proceso_actual = None


    else:

        ventana.after(
            500,
            revisar_proceso
        )





def ejecutar_demo():

    global proceso_actual


    ventana.withdraw()


    proceso_actual = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "tests.test_demo"
        ],
        cwd=BASE_DIR
    )


    ventana.after(
        500,
        revisar_proceso
    )





def ejecutar_main():

    global proceso_actual


    ventana.withdraw()


    proceso_actual = subprocess.Popen(
        [
            sys.executable,
            "main.py"
        ],
        cwd=BASE_DIR
    )


    ventana.after(
        500,
        revisar_proceso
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


ventana.resizable(
    False,
    False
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