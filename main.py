def on_pin_pressed_p2():
    # Відтворення музики Sawtooth
    music.play_tone(262, music.beat(BeatFraction.WHOLE))
    music.play_melody("C D E F G A B C5 ", 120)
    # Пауза 1 удар
    basic.pause(500)
    # Встановлюємо гучність
    music.set_volume(140)
    # Власна мелодія
    music.play_melody("C E G C5 B A G F ", 120)
    # Пауза 2 удари
    basic.pause(1000)
    # Мелодія "Gilroy"
    music.play_melody("G F E D C B A G ", 120)
    # Пауза 2 удари
    basic.pause(1000)
    # Мелодія "nyan" один раз
    music.start_melody(music.built_in_melody(Melodies.NYAN), MelodyOptions.ONCE)
input.on_pin_pressed(TouchPin.P2, on_pin_pressed_p2)
