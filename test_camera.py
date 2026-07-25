import cv2


for i in range(5):

    cap = cv2.VideoCapture(i)

    if cap.isOpened():
        print("Camara encontrada:", i)
        cap.release()

    else:
        print("No disponible:", i)