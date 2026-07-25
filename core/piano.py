import cv2


class Piano:

    def __init__(self):

        self.notes = [
            "C4",
            "D4",
            "E4",
            "F4",
            "G4",
            "A4",
            "B4"
        ]

        self.keys = []


    def create_keys(self, frame):

        self.keys.clear()

        h, w, _ = frame.shape

        keyboard_width = int(w * 0.75)

        start_x = (w - keyboard_width) // 2

        key_width = keyboard_width // len(self.notes)

        key_height = 180

        y = h - key_height - 20

        bottom_margin = 80

        for i, note in enumerate(self.notes):

            x1 = start_x + i * key_width
            x2 = start_x + (i + 1) * key_width

            self.keys.append({
                "note": note,
                "x1": x1,
                "y1": y,
                "x2": x2,
                "y2": h - bottom_margin
            })


    def draw(self, frame):

        self.create_keys(frame)

        for key in self.keys:

            cv2.rectangle(
                frame,
                (key["x1"], key["y1"]),
                (key["x2"], key["y2"]),
                (255, 255, 255),
                2
            )

            cv2.putText(
                frame,
                key["note"],
                (key["x1"] + 15, key["y2"] - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2
            )

        return frame