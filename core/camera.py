import cv2


class Camera:

    def __init__(self, index=None):

        if index is not None:

            self.cap = cv2.VideoCapture(index)

            return


        self.cap = None


        for i in range(5):

            cap = cv2.VideoCapture(i)

            if cap.isOpened():

                ok, _ = cap.read()

                if ok:

                    self.cap = cap

                    print(f"Usando cámara {i}")

                    break

                cap.release()


        if self.cap is None:

            raise Exception("No se encontró ninguna cámara.")

    def read(self):

        success, frame = self.cap.read()

        if not success:
            return None

        return cv2.flip(frame,1)


    def release(self):

        self.cap.release()
        
    #def read(self):

    #    success, frame = self.cap.read()

    #    print("Camara:", success)

    #    if not success:
    #        return None

    #    return cv2.flip(frame,1)