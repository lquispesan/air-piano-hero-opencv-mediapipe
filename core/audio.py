import pygame.midi


class Audio:

    def __init__(self):

        pygame.midi.init()

        self.player = pygame.midi.Output(0)

        self.player.set_instrument(0)

        self.active_notes = set()

    def note_on(self, note, velocity=100):

        if note not in self.active_notes:

            self.player.note_on(
                note,
                velocity
            )

            self.active_notes.add(note)

    def note_off(self, note):

        if note in self.active_notes:

            self.player.note_off(
                note,
                100
            )

            self.active_notes.remove(note)

    def close(self):

        self.player.close()

        pygame.midi.quit()