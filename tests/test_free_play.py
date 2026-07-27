import cv2

from core.camera import Camera
from core.mediapipe_detector import HandDetector
from core.piano import Piano
from core.audio import Audio
from core.perspective import Perspective


# Cámara
camera = Camera(1)


# Detector de manos
detector = HandDetector()


# Piano
piano = Piano()


# Audio
audio = Audio()



# Primer frame
frame = camera.read()

if frame is None:
    camera.release()
    exit()



# Perspectiva
perspective = Perspective(
    frame.shape[1],
    frame.shape[0]
)



# Crear teclado
piano.create_keys(frame)



# Teclas activas por mano
last_keys = {}



while True:


    frame = camera.read()


    if frame is None:
        continue



    # detectar manos
    frame = detector.find_hands(frame)



    hands = detector.get_landmarks(frame)



    # apagar iluminación anterior
    for key in piano.keys:
        key["active"] = False



    for i, hand in enumerate(hands):


        dedo_indice = hand[8]


        x = dedo_indice[1]
        y = dedo_indice[2]



        pressed = piano.get_pressed_key(
            x,
            y
        )



        if pressed:


            pressed["active"] = True



            # cambio de tecla
            if last_keys.get(i) != pressed["midi"]:


                # apagar nota anterior
                if last_keys.get(i) is not None:

                    audio.note_off(
                        last_keys[i]
                    )



                # tocar nueva nota
                audio.note_on(
                    pressed["midi"]
                )


                last_keys[i] = pressed["midi"]



        else:


            # soltar nota
            if last_keys.get(i) is not None:


                audio.note_off(
                    last_keys[i]
                )


                last_keys[i] = None




        cv2.circle(
            frame,
            (x,y),
            15,
            (0,255,0),
            cv2.FILLED
        )




    # dibujar piano
    frame = piano.draw(
        frame,
        perspective
    )



    cv2.putText(
        frame,
        "ESC: Menu",
        (
            frame.shape[1]-150,
            30
        ),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (140,140,140),
        1,
        cv2.LINE_AA
    )



    cv2.imshow(
        "Air Piano Free Play",
        frame
    )



    key = cv2.waitKey(1) & 0xFF


    if key == 27:
        break




# apagar notas activas

for midi in last_keys.values():

    audio.note_off(midi)



audio.close()

camera.release()

cv2.destroyAllWindows()