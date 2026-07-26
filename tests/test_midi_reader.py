from core.midi_reader import MidiReader


reader = MidiReader(
    "assets/songs/mario_bros_main_theme.mid"
)


notes = reader.load()


print("Cantidad de notas:", len(notes))


midis = []

for note in notes:
    midis.append(note["midi"])


print("Nota más baja:", min(midis))
print("Nota más alta:", max(midis))


print("Primeras 20 notas:")

for note in notes[:20]:
    print(note)