import random

from core.note import Note


class Game:

    def __init__(self):

        self.notes = []

        self.spawn_timer = 0

        self.spawn_interval = 60

    def spawn_note(self, piano):

        key = random.choice(piano.keys)

        width = key["x2"] - key["x1"] - 10

        note = Note(
            x=key["x1"] + 5,
            y=0,
            width=width,
            height=30,
            midi=key["midi"]
        )

        self.notes.append(note)

    def update(self, piano, frame):

        self.spawn_timer += 1

        if self.spawn_timer >= self.spawn_interval:

            self.spawn_note(piano)

            self.spawn_timer = 0

        for note in self.notes:

            note.update()

        self.notes = [
            note
            for note in self.notes
            if note.active and not note.is_out(frame)
        ]

    def draw(self, frame):

        for note in self.notes:

            note.draw(frame)

        return frame

    def check_hit(self, midi, piano):

        for note in self.notes:

            if not note.active:
                continue

            if note.midi != midi:
                continue

            for key in piano.keys:

                if key["midi"] != midi:
                    continue

                note_bottom = note.y + note.height

                if key["y1"] - 20 <= note_bottom <= key["y2"]:

                    note.active = False

                    return True

        return False