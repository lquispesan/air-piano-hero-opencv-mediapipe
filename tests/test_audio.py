import time

from core.audio import Audio


audio = Audio()

audio.note_on(60)

time.sleep(2)

audio.note_off(60)

audio.close()