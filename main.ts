input.onPinPressed(TouchPin.P2, function () {
    // Відтворення музики Sawtooth
    music.playTone(262, music.beat(BeatFraction.Whole))
    music.playMelody("C D E F G A B C5 ", 120)
    // Пауза 1 удар
    basic.pause(500)
    // Встановлюємо гучність
    music.setVolume(140)
    // Власна мелодія
    music.playMelody("C E G C5 B A G F ", 120)
    // Пауза 2 удари
    basic.pause(1000)
    // Мелодія "Gilroy"
    music.playMelody("G F E D C B A G ", 120)
    // Пауза 2 удари
    basic.pause(1000)
    // Мелодія "nyan" один раз
    music.startMelody(music.builtInMelody(Melodies.Nyan), MelodyOptions.Once)
})
