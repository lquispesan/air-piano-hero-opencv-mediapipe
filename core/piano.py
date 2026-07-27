import cv2


class Piano:

    def __init__(self,
        min_midi=60,
        max_midi=71
    ):
        self.min_midi = min_midi
        self.max_midi = max_midi
        self.notes = []

        for midi in range(
            self.min_midi,
            self.max_midi + 1
        ):
            self.notes.append(
                (str(midi), midi)
            )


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


    def get_key_color(self, index, active=False):

        import colorsys

        total = len(self.keys)

        hue = 0 + (
            index * (340 / max(total - 1, 1))
        )


        if active:
            saturation = 1.0
            value = 1.0
        else:
            saturation = 0
            value = 1.0


        r, g, b = colorsys.hsv_to_rgb(
            hue / 360,
            saturation,
            value
        )

        return (
            int(b * 255),
            int(g * 255),
            int(r * 255)
        )

    def draw(
        self,
        frame,
        perspective=None
    ):

        if not self.keys:
            self.create_keys(frame)


        overlay = frame.copy()


        for index, key in enumerate(self.keys):


            # ============================
            # COLORES
            # ============================

            if key["active"]:

                # color según posición de tecla
                color = self.get_key_color(
                    index,
                    True
                )

                fill_color = color


            else:

                # tecla normal blanca
                color = (
                    0,
                    0,
                    0
                )

                fill_color = (
                    255,
                    255,
                    255
                )



            width = key["x2"] - key["x1"]
            height = key["y2"] - key["y1"]



            # ============================
            # SIN PERSPECTIVA
            # ============================

            if perspective is None:


                cv2.rectangle(
                    overlay,
                    (
                        key["x1"],
                        key["y1"]
                    ),
                    (
                        key["x2"],
                        key["y2"]
                    ),
                    fill_color,
                    cv2.FILLED
                )


                cv2.rectangle(
                    frame,
                    (
                        key["x1"],
                        key["y1"]
                    ),
                    (
                        key["x2"],
                        key["y2"]
                    ),
                    color,
                    2
                )


                text_x = key["x1"] + 15
                text_y = key["y2"] - 20



            # ============================
            # CON PERSPECTIVA
            # ============================

            else:


                pts = perspective.project_rect(
                    key["x1"],
                    key["y1"],
                    width,
                    height
                )


                cv2.fillPoly(
                    overlay,
                    [
                        pts
                    ],
                    fill_color
                )


                cv2.polylines(
                    frame,
                    [
                        pts
                    ],
                    True,
                    color,
                    2
                )


                text_x = int(
                    (pts[2][0] + pts[3][0]) / 2
                ) - 10


                text_y = int(
                    (pts[2][1] + pts[3][1]) / 2
                )



            # ============================
            # TEXTO
            # ============================

            cv2.putText(
                frame,
                key["note"],
                (
                    text_x,
                    text_y
                ),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (
                    0,
                    0,
                    0
                ),
                2
            )


        # ============================
        # TRANSPARENCIA TECLADO
        # ============================

        frame[:] = cv2.addWeighted(
            overlay,
            0.35,
            frame,
            0.65,
            0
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