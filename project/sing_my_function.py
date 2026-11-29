import sounddevice as sd
import matplotlib.pyplot as plt
import numpy as np
import sys
sd.default.samplerate = 44100
sd.default.channels = 2

t = 2
duration = t
f = 440
volume = 0.2
x = np.arange(0, duration, 1 / 44100)
data = volume * np.sin((2*np.pi) * f * x)


fig, ax = plt.subplots()
ax.plot(x, data)
# ax.set_xlim(0, 0.01)
fig.savefig("test.png")
#print(len(data))
#print(len(data) / 44100)

#sd.play(data)
#sd.wait()

# working on pitch function


pitch_dict = {"C3": 130.8128, "C#3/Db3": 138.5913, "D3": 146.8324, "Eb3/D#3": 155.5635, "E3": 164.8138, "F3": 174.6141, "F#3/Gb3": 184.9972, "G3": 195.9977, "Ab3/G#3": 207.6523, "A3": 220.0, "Bb3/A#3": 233.0819, "B3": 246.9417,
              "C4": }
def _pitch(note, duration):
    # docstring
    if ("3" not in note) and ("4" not in note) and ("5" not in note):
        print("No octave specification, must be in standard notation (NoteOctave) only!")
    else:
        for notes in pitch_dict:
            if note in notes:
                note = notes
        if (note in pitch_dict) and (duration > 0):
            x = np.arange(0, duration, 1 / 44100)
            pitch_frequency = pitch_dict[note]
            sine_wave_frequency = np.sin((2*np.pi) * pitch_frequency * x)
            sd.play(sine_wave_frequency)
            sd.wait()
        elif (note not in pitch_dict) and (duration > 0):
            print("Not a recognize pitch, middle three octaves and standard notation only!")
        else:
            print("Not a valid duration, nonnegative time only!")

# if name == main bloc