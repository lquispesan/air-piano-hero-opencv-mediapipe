import cv2
import colorsys


class Note:

    def __init__(
        self,
        x,
        y,
        width,
        height,
        midi,
        speed_multiplier=1,
        color_index=0,
        total_keys=12
    ):

        self.x = x
        self.y = y

        self.active = True
        self.hit = False

        self.width = width
        self.height = height

        self.midi = midi

        self.speed = 5 * speed_multiplier

        # color dinámico según la tecla
        self.color = self.get_note_color(
            color_index,
            total_keys
        )


    def get_note_color(
        self,
        index,
        total
    ):

        # HSV:
        # 120° verde
        # 240° azul
        # 360° rojo

        hue = 0 + (
            index * (340 / max(total - 1, 1))
        )


        r, g, b = colorsys.hsv_to_rgb(
            hue / 360,
            1,
            1
        )


        # OpenCV usa BGR
        return (
            int(b * 255),
            int(g * 255),
            int(r * 255)
        )



    def update(self):

        self.y += self.speed



    def draw(
        self,
        frame,
        perspective=None
    ):


        if perspective is None:


            cv2.rectangle(
                frame,
                (
                    int(self.x),
                    int(self.y)
                ),
                (
                    int(self.x + self.width),
                    int(self.y + self.height)
                ),
                self.color,
                cv2.FILLED
            )


            return frame



        pts = perspective.project_rect(
            self.x,
            self.y,
            self.width,
            self.height
        )


        cv2.fillPoly(
            frame,
            [
                pts
            ],
            self.color
        )


        return frame




    def is_colliding(
        self,
        key
    ):

        note_bottom = self.y + self.height


        return (
            self.x >= key["x1"] and
            self.x + self.width <= key["x2"] and
            note_bottom >= key["y1"]
        )




    def is_out(
        self,
        frame
    ):

        h = frame.shape[0]

        return self.y > h