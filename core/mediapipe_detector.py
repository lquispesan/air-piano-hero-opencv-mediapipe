import cv2
import mediapipe as mp


class HandDetector:

    def __init__(self, max_hands=2):

        self.mpHands = mp.solutions.hands

        self.hands = self.mpHands.Hands(
            max_num_hands=max_hands,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

        self.mpDraw = mp.solutions.drawing_utils

        # Evita errores si se llama antes de detectar
        self.results = None


    def find_hands(self, img, draw=True):

        # OpenCV usa BGR, MediaPipe usa RGB
        imgRGB = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2RGB
        )

        # Procesar imagen
        self.results = self.hands.process(imgRGB)


        # Dibujar puntos de la mano
        if self.results.multi_hand_landmarks:

            for hand in self.results.multi_hand_landmarks:

                if draw:

                    self.mpDraw.draw_landmarks(
                        img,
                        hand,
                        self.mpHands.HAND_CONNECTIONS
                    )

        return img


    def get_landmarks(self, img, hand_no=0):

        lmList = []


        # Verifica que exista detección
        if self.results and self.results.multi_hand_landmarks:


            hand = self.results.multi_hand_landmarks[hand_no]


            # Tamaño de la imagen
            h, w, c = img.shape


            for id, lm in enumerate(hand.landmark):

                # Convertir coordenadas normalizadas a píxeles
                cx = int(lm.x * w)
                cy = int(lm.y * h)


                lmList.append(
                    [
                        id,
                        cx,
                        cy
                    ]
                )

        return lmList