import tkinter as tk


def show_results(score):

    save_highscore(score.points)

    ventana = tk.Tk()

    ventana.title(
        "Resultados - Air Piano Hero"
    )

    ventana.geometry(
        "400x350"
    )

    ventana.resizable(
        False,
        False
    )


    titulo = tk.Label(
        ventana,
        text="Resultado Final",
        font=(
            "Arial",
            20,
            "bold"
        )
    )

    titulo.pack(
        pady=20
    )


    datos = f"""
Puntaje: {score.points}

Aciertos: {score.hits}

Fallos: {score.misses}

Combo máximo: {score.max_combo}

Precisión: {score.get_accuracy():.2f}%
"""


    label = tk.Label(
        ventana,
        text=datos,
        font=(
            "Arial",
            14
        )
    )

    label.pack(
        pady=10
    )


    boton = tk.Button(
        ventana,
        text="Volver al menú",
        width=20,
        command=ventana.destroy
    )


    boton.pack(
        pady=20
    )


    ventana.mainloop()
def save_highscore(points):

    try:
        with open("highscore.txt", "r") as f:
            highscore = int(f.read())

    except:
        highscore = 0


    if points > highscore:

        with open("highscore.txt", "w") as f:
            f.write(str(points))