import time
import winsound   # for Windows (works for demo)

notes = {
    "C": 261,
    "D": 294,
    "E": 329,
    "F": 349,
    "G": 392,
    "A": 440,
    "B": 494
}

melody = ["C","C","G","G","A","A","G"]

for note in melody:
    winsound.Beep(notes[note], 300)
    time.sleep(0.1)
