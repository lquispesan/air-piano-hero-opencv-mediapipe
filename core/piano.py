import cv2


class Piano:

    def __init__(self):

        self.keys = []

        self.create_keys()


    def create_keys(self):

        notas = [
            "C4",
            "D4",
            "E4",
            "F4",
            "G4",
            "A4",
            "B4"
        ]

        x = 100
        y = 400

        width = 100
        height = 200


        for nota in notas:

            key = {
                "nota": nota,
                "x1": x,
                "y1": y,
                "x2": x + width,
                "y2": y + height
            }

            self.keys.append(key)

            x += width



    def draw(self, frame):

        for key in self.keys:

            cv2.rectangle(
                frame,
                (key["x1"], key["y1"]),
                (key["x2"], key["y2"]),
                (255,255,255),
                2
            )

            cv2.putText(
                frame,
                key["nota"],
                (
                    key["x1"] + 30,
                    key["y2"] - 20
                ),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255,255,255),
                2
            )

        return frame