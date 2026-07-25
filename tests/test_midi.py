import pygame.midi

pygame.midi.init()

print("Dispositivos encontrados:")

for i in range(pygame.midi.get_count()):
    print(i, pygame.midi.get_device_info(i))

pygame.midi.quit()
