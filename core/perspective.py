import numpy as np


class Perspective:

    def __init__(
        self,
        frame_width,
        frame_height,
        vanish_y=0,
        near_scale=1.0,
        far_scale=0.45
    ):

        self.frame_width = frame_width
        self.frame_height = frame_height

        self.center_x = frame_width / 2

        self.vanish_y = vanish_y

        self.near_scale = near_scale
        self.far_scale = far_scale


    def get_scale(self, y):

        t = y / self.frame_height

        return self.far_scale + (
            self.near_scale - self.far_scale
        ) * t


    def project_rect(
        self,
        x,
        y,
        width,
        height
    ):

        top_scale = self.get_scale(y)

        bottom_scale = self.get_scale(y + height)

        center = x + width / 2

        top_center = self.center_x + (
            center - self.center_x
        ) * top_scale

        bottom_center = self.center_x + (
            center - self.center_x
        ) * bottom_scale

        top_width = width * top_scale

        bottom_width = width * bottom_scale

        pts = np.array([
            [
                int(top_center - top_width / 2),
                int(y)
            ],
            [
                int(top_center + top_width / 2),
                int(y)
            ],
            [
                int(bottom_center + bottom_width / 2),
                int(y + height)
            ],
            [
                int(bottom_center - bottom_width / 2),
                int(y + height)
            ]
        ], np.int32)

        return pts