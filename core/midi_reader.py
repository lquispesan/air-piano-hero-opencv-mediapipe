import pretty_midi


class MidiReader:

    def __init__(self, path):

        self.path = path

        self.notes = []


    def load(self):

        midi = pretty_midi.PrettyMIDI(
            self.path
        )

        for instrument in midi.instruments:

            for note in instrument.notes:

                pitch = note.pitch

                # mover notas fuera del rango C4-B4
                while pitch < 60:
                    pitch += 12

                while pitch > 71:
                    pitch -= 12


                self.notes.append({

                    "midi": pitch,

                    "start": note.start,

                    "end": note.end

                })


        self.notes.sort(
            key=lambda x: x["start"]
        )


        return self.notes