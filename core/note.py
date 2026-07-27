import cv2


class Note:

    def __init__(
        self,
        x,
        y,
        width,
        height,
        midi,
        color=(0, 255, 255),
        speed_multiplier=1
    ):

        self.x = x
        self.y = y

        self.active = True
        self.hit = False

        self.width = width
        self.height = height

        self.midi = midi

        self.speed = 5 * speed_multiplier

        self.color = color

        self.active = True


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
                (int(self.x), int(self.y)),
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
            [pts],
            self.color
        )

        return frame

    def is_colliding(self, key):

        note_bottom = self.y + self.height

        return (
            self.x >= key["x1"] and
            self.x + self.width <= key["x2"] and
            note_bottom >= key["y1"]
        )


    def is_out(self, frame):

        h, _, = frame.shape[:2]

        return self.y > h