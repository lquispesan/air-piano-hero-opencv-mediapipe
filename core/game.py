#import random
import time
from core.note import Note


class Game:

    def __init__(
        self,
        song_notes,
        speed_multiplier=1,
        spawn_offset=0,
        hit_cooldown=0
    ):

        self.notes = []

        self.song_notes = song_notes

        self.current_note = 0

        self.start_time = time.time()

        self.spawn_delay = 2

        self.speed_multiplier = speed_multiplier

        self.spawn_offset = spawn_offset

        self.hit_cooldown = hit_cooldown

        self.last_hit = {}

    def spawn_note(self, piano, midi):

        for key in piano.keys:

            if key["midi"] == midi:

                width = key["x2"] - key["x1"] - 10

                note = Note(
                    x=key["x1"] + 5,
                    y=0,
                    width=width,
                    height=20,
                    midi=midi,
                    speed_multiplier=self.speed_multiplier,
                    color_index=midi - piano.min_midi,
                    total_keys=len(piano.keys)
                )

                self.notes.append(note)

                break

    def update(self, piano, frame):

        self.song_time = time.time() - self.start_time

        while (
            self.current_note < len(self.song_notes)
            and self.song_notes[self.current_note]["start"] <= self.song_time + self.spawn_offset
        ):

            self.spawn_note(
                piano,
                self.song_notes[self.current_note]["midi"]
            )

            self.current_note += 1

        for note in self.notes:

            note.update()

        self.notes = [
            note
            for note in self.notes
            if note.active and not note.is_out(frame)
        ]

    def draw(
        self,
        frame,
        perspective=None
    ):

        for note in self.notes:

            note.draw(
                frame,
                perspective
            )

        return frame

    def check_hit(self, midi, piano):

        closest_note = None
        closest_distance = 9999

        for note in self.notes:

            if not note.active:
                continue

            if note.midi != midi:
                continue

            for key in piano.keys:

                if key["midi"] != midi:
                    continue

                note_bottom = note.y + note.height

                distancia = abs(note_bottom - key["y1"])

                if (
                    key["y1"] - 40 <= note_bottom <= key["y2"]
                    and distancia < closest_distance
                ):
                    closest_note = note
                    closest_distance = distancia


        if closest_note:

            closest_note.active = False

            return True


        return False