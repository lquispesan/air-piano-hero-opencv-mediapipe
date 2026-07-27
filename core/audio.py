import pygame.midi


class Audio:

    def __init__(self):

        pygame.midi.init()

        self.player = pygame.midi.Output(0)

        self.player.set_instrument(0)


    def note_on(self, note, velocity=100):

        self.player.note_on(
            note,
            velocity
        )


    def note_off(self, note):

        self.player.note_off(
            note,
            100
        )


    def close(self):

        self.player.close()

        pygame.midi.quit()