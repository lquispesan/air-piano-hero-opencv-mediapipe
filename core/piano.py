import cv2


class Piano:

    def __init__(self):

        self.notes = [
            ("C4", 60),
            ("D4", 62),
            ("E4", 64),
            ("F4", 65),
            ("G4", 67),
            ("A4", 69),
            ("B4", 71)
        ]

        self.keys = []


    def create_keys(self, frame):

        self.keys.clear()

        h, w, _ = frame.shape

        keyboard_width = int(w * 0.5)

        start_x = (w - keyboard_width) // 2

        key_width = keyboard_width // len(self.notes)

        key_height = 180

        y = h - key_height - 20

        bottom_margin = 40

        for i, (note, midi) in enumerate(self.notes):

            x1 = start_x + i * key_width
            x2 = start_x + (i + 1) * key_width

            self.keys.append({
                "note": note,
                "midi": midi,
                "x1": x1,
                "y1": y,
                "x2": x2,
                "y2": h - bottom_margin,
                "active":False
            })


    def draw(self, frame):

        if not self.keys:

            self.create_keys(frame)

        for key in self.keys:


            color = (0, 255, 0) if key["active"] else (255, 255, 255)
            cv2.rectangle(
                frame,
                (key["x1"], key["y1"]),
                (key["x2"], key["y2"]),
                color,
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

    def get_pressed_key(self, x, y):

        for key in self.keys:

            if (
                key["x1"] <= x <= key["x2"] and
                key["y1"] <= y <= key["y2"]
            ):
                return key

        return None