import pretty_midi


class MidiReader:

    def __init__(
        self,
        path,
        min_midi=60,
        max_midi=71
    ):

        self.path = path

        self.min_midi = min_midi
        self.max_midi = max_midi

        self.notes = []


    def load(self):

        midi = pretty_midi.PrettyMIDI(
            self.path
        )

        for instrument in midi.instruments:

            for note in instrument.notes:

                pitch = note.pitch

                
                while pitch < self.min_midi:
                    pitch += 12

                while pitch > self.max_midi:
                    pitch -= 12


                self.notes.append({

                    "midi": pitch,

                    "start": note.start,

                    "end": note.end

                })


        self.notes.sort(
            key=lambda x: x["start"]
        )

        """
        filtered = []

        last_time = -1

        for note in self.notes:

            if note["start"] != last_time:
                filtered.append(note)
                last_time = note["start"]

        self.notes = filtered
        
        simple = []

        for i, note in enumerate(self.notes):

            if i % 2 == 0:
                simple.append(note)

        self.notes = simple
        """

        return self.notes