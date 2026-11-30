import sounddevice as sd
import matplotlib.pyplot as plt
import numpy as np
import sys
#sd.default.samplerate = 44100
sd.default.channels = 2

# tests and sample code

'''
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

'''


# working on pitch function


pitch_dict = {"C3": 130.8128, "C#3/Db3": 138.5913, "D3": 146.8324, "Eb3/D#3": 155.5635, "E3": 164.8138, "F3": 174.6141, "F#3/Gb3": 184.9972, "G3": 195.9977, "Ab3/G#3": 207.6523, "A3": 220.0, "Bb3/A#3": 233.0819, "B3": 246.9417,
              "C4": 261.6256, "C#4/Db4": 277.1826, "D4": 293.6648, "Eb4/D#4": 311.1270, "E4": 329.6276, "F4": 349.2282, "F#4/Gb4": 369.9944, "G4": 391.9954, "Ab4/G#4": 415.3047, "A4": 440.0, "Bb4/A#4": 466.1638, "B4": 493.8833,
              "C5": 523.2511, "C#5/Db5": 554.3653, "D5": 587.3295, "Eb5/D#5": 622.2540, "E5": 659.2551, "F5": 698.4565, "F#5/Gb5": 739.9888, "G5": 783.9909, "Ab5/G#5": 830.6094, "A5": 880.0, "Bb5/A#5": 932.3275, "B5": 987.7666}


def _pitch1(note, duration):
    """
    docstring ...
    """
    if note == "s":
        x = np.arange(0, duration, 1 / 44100)
        sd.play(x)
        sd.wait()
    elif ("3" not in note) and ("4" not in note) and ("5" not in note):
        print("No (or incorrect) octave specification, must be in standard notation (NoteOctave) only! (or not middle 3 octaves)")
    elif ("A" not in note) and ("B" not in note) and ("C" not in note) and ("D" not in note) and ("E" not in note) and ("F" not in note) and ("G" not in note):
        print("No (or incorrect) pitch specification, must be in standard notation (NoteOctave) only!")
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
        else:
            print("Not a valid duration, nonnegative, nonzero time only!")


# revising the pitch function

def _pitch(note, duration, Fs = 44100):
    """
    docstring ...
    """
    if (note == "s") and (duration > 0):
        wave = np.zeros(round(duration * Fs))
    elif note == "s":
        raise ValueError(f"Rest note has an invalid duration, nonnegative, nonzero times only!: {duration}")
    elif ("3" not in note) and ("4" not in note) and ("5" not in note):
        raise  ValueError(f"No (or incorrect) octave specification, must be in standard notation (NoteOctave) only! (or not middle 3 octaves): {note}")
    elif ("A" not in note) and ("B" not in note) and ("C" not in note) and ("D" not in note) and ("E" not in note) and ("F" not in note) and ("G" not in note):
        raise ValueError(f"No (or incorrect) pitch specification, must be in standard notation (NoteOctave) only!: {note}")
    else:
        for notes in pitch_dict:
            if note in notes:
                note = notes
        if (note in pitch_dict) and (duration > 0):
            x = np.arange(0, duration, 1 / Fs)
            pitch_frequency = pitch_dict[note]
            wave = np.sin((2*np.pi) * pitch_frequency * x)
            wave = np.clip(10 * wave, -1, 1)
        else:
            raise ValueError(f"Not a valid duration, nonnegative, nonzero time only, or note not in library or incorrect!: {note}, {duration}")
    return wave


# working on riff function

def _riff(notes, durations, Fs = 44100):
    """
    Docstring...
    in: notes and durations as two seperate lists
    out: an 1D array of the entire wave compiled from the multiple notes
    """
    riff_wave = np.array([])
    if len(notes) == len(durations):
        for note, duration in zip(notes, durations):
            wave = _pitch(note, duration, Fs = Fs)
            riff_wave = np.concatenate([riff_wave, wave])
    else:
        raise ValueError(f"Each note doesn't have a matching duration, or visa versa, list's lengths differ")

    return riff_wave


def sing(song, Fs = 44100):
    """
    Docstring...
    in: song, which is a list of touples of note then duration
    out: plays the wave that is an array created by _pitch combined together every note with _riff
    """
    notes = []
    for pair in song:
        notes.append(pair[0])
    durations = []
    for pair in song:
        durations.append(pair[1])

    sd.play(_riff(notes, durations, Fs = Fs), Fs)
    sd.wait()

# if name == main bloc
# if running the whole file then play funky town riff 

if __name__ == "__main__":
    song = [("s", 0.25), ("C5", 0.25), ("s", 0.25), ("C5", 0.25), ("s", 0.25), 
            ("A#4", 0.25), ("s", 0.25), ("C5", 0.25), ("s", 0.5), ("G4", 0.5), 
            ("s", 0.5), ("G4", 0.25), ("s", 0.25), ("C5", 0.25), ("s", 0.25),
            ("F5", 0.25), ("s", 0.25), ("E5", 0.25), ("s", 0.25), ("C5", 0.25),
            ("s", 0.25)]
    q = 0.4   # one beat, in seconds

    ode = [("E4", q), ("E4", q), ("F4", q), ("G4", q),
        ("G4", q), ("F4", q), ("E4", q), ("D4", q),
        ("C4", q), ("C4", q), ("D4", q), ("E4", q),
        ("E4", 1.5*q), ("D4", 0.5*q), ("D4", 2*q)]
    
    e = 0.18   # one eighth note, in seconds

    vamp1 = [("Eb3", 3*e), ("Bb3", e), ("s", e), ("Db4", e), ("C4", e), ("Bb3", e)]
    vamp2 = [("D3", 3*e),  ("A3", e),  ("s", e), ("C4", e),  ("Bb3", e), ("A3", e)]

    melody = [("A4", e), ("Bb4", e), ("C#5", 2*e), ("D5", e), ("s", e), ("C#5", e), ("Bb4", e),
          ("A4", 3*e), ("G4", e), ("F4", e), ("E4", e), ("F4", e), ("G4", e),
          ("A4", 2*e), ("Bb4", e), ("A4", e), ("G#4", e), ("A4", 3*e),
          ("s", 2*e), ("D5", e), ("F5", e), ("E5", e), ("D5", e), ("C#5", e), ("D5", 3*e)]

    song_hard = (vamp1 + vamp2) * 2 + melody

    x = 60 / 160 / 4    # one sixteenth note at 160 BPM, in seconds

    gallop = [("E3", 2*x), ("E3", x), ("E3", x)]

    bar1 = gallop * 2 + [("F3", 2*x), ("E3", 2*x), ("Bb3", 2*x), ("A3", 2*x)]
    bar2 = gallop * 2 + [("G3", x), ("F#3", x), ("F3", x), ("E3", x),
                     ("B3", 2*x), ("Bb3", 2*x)]

    run = [("E4", x), ("F4", x), ("G#4", x), ("A4", x),
       ("B4", x), ("C5", x), ("D#5", x), ("E5", 4*x), ("s", 5*x)]

    breakdown = [("E3", x), ("s", x), ("E3", x), ("s", 2*x),
             ("E3", x), ("s", x), ("E3", x), ("s", x),
             ("Bb3", 3*x), ("s", x), ("A3", 2*x), ("s", x)]

    metal = (bar1 + bar2) * 2 + run + breakdown


    sing(song_hard, Fs = 44100)

    #w = _pitch("E3", 1.0)
    #w_dist = np.clip(5 * w, -1, 1)
    #sd.play(w_dist)
    #sd.wait()