import cv2



from core.camera import Camera
from core.mediapipe_detector import HandDetector
from core.piano import Piano
from core.audio import Audio
from core.midi_reader import MidiReader
from core.game import Game
from core.perspective import Perspective
from core.score import Score
from core.results import show_results

# Inicializar cámara
camera = Camera(1)

# Inicializar detector de manos
detector = HandDetector()

# Inicializar el piano
piano = Piano()

# Inicializar el audio
audio = Audio()

# Inicializar el Score
score = Score()

midi = MidiReader(
    "assets/songs/mario_bros_main_theme.mid"
)

song_notes = midi.load()


# Inicializar game
game = Game(song_notes)

frame = camera.read()

perspective = Perspective(
    frame.shape[1],
    frame.shape[0]
)

piano.create_keys(frame)


last_keys = {}

while True:

    # Capturar frame de la cámara
    frame = camera.read()

    if frame is None:
        continue


    # Detectar manos y dibujar puntos
    frame = detector.find_hands(frame)

    game.update(piano, frame)


    hands = detector.get_landmarks(frame)
    for key in piano.keys:
        key["active"] = False

    for i, hand in enumerate(hands):

        # Punto 8 = punta del dedo índice
        dedo_indice = hand[8]

        #print("Indice:",dedo_indice)

        x = dedo_indice[1]
        y = dedo_indice[2]



        pressed = piano.get_pressed_key(x, y)

        if pressed:

            pressed["active"] = True

            
            if last_keys.get(i) != pressed["midi"]:

                if last_keys.get(i) is not None:
                    audio.note_off(last_keys[i])

                audio.note_on(pressed["midi"])
                if game.check_hit(
                    pressed["midi"],
                    piano
                ):

                    score.hit()

                    print("HIT")


                else:

                    score.miss()

                    print("MISS")


                print(
                    "Mano:",
                    i,
                    pressed["note"],
                    pressed["midi"]
                )

                last_keys[i] = pressed["midi"]

        else:

            if last_keys.get(i) is not None:

                audio.note_off(last_keys.get(i))

                last_keys[i] = None

        cv2.circle(
            frame,
            (x, y),
            15,
            (0, 255, 0),
            cv2.FILLED
        )

    # Dibujar piano con perspectiva
    frame = piano.draw(
        frame,
        perspective
    )

    # Dibujar notas con perspectiva
    frame = game.draw(
        frame,
        perspective
    )

    cv2.putText(
        frame,
        "ESC: Menu",
        (
            frame.shape[1] - 150,
            30
        ),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (140, 140, 140),
        1,
        cv2.LINE_AA
    )
    cv2.putText(
        frame,
        f"Score: {score.points}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )


    cv2.putText(
        frame,
        f"Combo: {score.combo}",
        (20,75),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255,255,255),
        2
    )


    # Mostrar imagen
    cv2.imshow(
        "Air Piano",
        frame
    )


    # Salir con tecla Q
    key = cv2.waitKey(1) & 0xFF

    if key == 27:   # ESC

        break


    try:
        with open("highscore.txt", "r") as f:
            highscore = int(f.read())
    except:
        highscore = 0

    if score.points > highscore:
        with open("highscore.txt", "w") as f:
            f.write(str(score.points))

# Liberar recursos
audio.close()
camera.release()
cv2.destroyAllWindows()
show_results(score)
