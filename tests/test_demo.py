import cv2


from core.camera import Camera
from core.piano import Piano
from core.midi_reader import MidiReader
from core.game import Game
from core.audio import Audio


camera = Camera(1)

piano = Piano()

audio = Audio()


frame = camera.read()

from core.perspective import Perspective

perspective = Perspective(
    frame.shape[1],
    frame.shape[0]
)


piano.create_keys(frame)


midi = MidiReader(
    "assets/songs/mario.mid",
    min_midi=48,
    max_midi=71
)

song_notes = midi.load()


game = Game(
    song_notes,
    speed_multiplier=2,
    spawn_offset=2,
    hit_cooldown=0.15
)
game.speed_multiplier = 2
game.spawn_delay = 2


playing_notes = []


while True:

    frame = camera.read()

    if frame is None:
        continue


    # apagar teclas del frame anterior
    for key in piano.keys:
        key["active"] = False


    game.update(
        piano,
        frame
    )


  


    # activar solo cuando la nota llega al teclado
    for note in game.notes:

        if not note.active:
            continue


        note_bottom = note.y + note.height
        print(
            "NOTA:",
            note.midi,
            "Y:",
            note.y,
            "BOTTOM:",
            note.y + note.height
        )

        if not note.hit:

            for key in piano.keys:

                if key["midi"] == note.midi:

                    hit_y = key["y1"]

                    if note_bottom >= hit_y:

                        audio.note_on(note.midi)

                        note.hit = True

                        # desaparecer inmediatamente
                        note.active = False


                        key["active"] = True


                    break



    frame = piano.draw(
        frame,
        perspective
    )

    frame = game.draw(
        frame,
        perspective
    )
    cv2.putText(
        frame,
        "ESC: Menu",
        (
            frame.shape[1] - 150,
            30
        ),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (140, 140, 140),
        1,
        cv2.LINE_AA
)
    cv2.imshow(
        "Air Piano DEMO",
        frame
    )


    key = cv2.waitKey(1) & 0xFF

    if key == 27:   # ESC
        break



for midi in playing_notes:

    audio.note_off(midi)


audio.close()
camera.release()
cv2.destroyAllWindows()

