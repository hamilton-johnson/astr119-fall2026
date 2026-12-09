# program will sing a song based on tuppled list of notes and durations
# extension will graph function, or functions, and play what they "sound" like

import sounddevice as sd
import matplotlib.pyplot as plt
import numpy as np
#import sys
sd.default.channels = 2


# working on pitch function


pitch_dict = {"C3": 130.8128, "C#3/Db3": 138.5913, "D3": 146.8324, "Eb3/D#3": 155.5635, "E3": 164.8138, "F3": 174.6141, "F#3/Gb3": 184.9972, "G3": 195.9977, "Ab3/G#3": 207.6523, "A3": 220.0, "Bb3/A#3": 233.0819, "B3": 246.9417,
              "C4": 261.6256, "C#4/Db4": 277.1826, "D4": 293.6648, "Eb4/D#4": 311.1270, "E4": 329.6276, "F4": 349.2282, "F#4/Gb4": 369.9944, "G4": 391.9954, "Ab4/G#4": 415.3047, "A4": 440.0, "Bb4/A#4": 466.1638, "B4": 493.8833,
              "C5": 523.2511, "C#5/Db5": 554.3653, "D5": 587.3295, "Eb5/D#5": 622.2540, "E5": 659.2551, "F5": 698.4565, "F#5/Gb5": 739.9888, "G5": 783.9909, "Ab5/G#5": 830.6094, "A5": 880.0, "Bb5/A#5": 932.3275, "B5": 987.7666}


# revising the pitch function

def _pitch(note, duration, Fs = 44100):
    """
    A function that returns a 1D array of points on a sine wave, as many points as there
    are samples.

    Parameters
     --------
       note: a string, middle three octaves, in note octave notations "A4"
       duration: a nonnegative, nonzero time duration corresponding to note
       Fs: a sample rate, set to a local default of 44100, can be called differently
    Return
     ----
       wave: a 1D array of the sine wave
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
            wave = np.clip(10 * wave, -.125, .125)
        else:
            raise ValueError(f"Not a valid duration, nonnegative, nonzero time only, or note not in library or incorrect!: {note}, {duration}")
    return wave

# working on riff function

def _riff(notes, durations, Fs = 44100):
    """
    A function that assembles two lists of notes and durations into one 1D array of 
    the sine wave for the entire riff. This function is called by sing and calls _pitch.

    Parameters
     --------
       notes: a list of notes, in the same format accepted by _pitch
       durations: a list of durations, corresponds by index to notes, must be same length
       Fs: a sample rate, set to a local default of 44100, can be called differently 
    Return
     ----
       riff_wave: a 1D array of all the notes and durations assembled into a riff as a sine wave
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
    A function the user calls. Plays a riff by unpacking a tuppled list of notes and duration pairs.
    This function calls _riff, which calls _pitch, then plays the product.

    Parameters
     --------
       song: a list of tupples, note and duration pairs
       Fs: a sample rate, set to a local default of 44100, can be called differently
    Return
     ----
       none, plays the final assembled wave
    """
    notes = []
    durations = []
    for pair in song:
        notes.append(pair[0])
        durations.append(pair[1])
        
    sd.play(_riff(notes, durations, Fs = Fs), Fs)
    sd.wait()

# extension

def _freq_samples(func, duration, Fs = 44100):
    """
    Purpose: evaluate a frequency function f(t) at every sample time.
    in: func (takes time array in s, returns frequency in Hz), duration (s), Fs (samples/s)
    out: 1D array of frequencies in Hz, one per sample
    """
    # TODO(human):
    # 1. build the time grid from 0 to duration with spacing 1/Fs
    # 2. evaluate func on the whole grid
    # 3. return the frequency array
    x = np.arange(0, duration, 1 / Fs)
    freqs = np.array(func(x))
    if freqs.shape != x.shape:
        freqs = np.full_like(x, func(x))
    return freqs



def _check_freqs(freqs, Fs = 44100):
    """
    Purpose: reject frequency arrays that can't be played correctly.
    in: freqs (1D array in Hz, may contain np.nan for gaps), Fs (samples/s)
    out: nothing; raises ValueError if a frequency is invalid
    """
    # TODO(human):
    # 1. ignore np.nan values (those are intentional gaps)
    # 2. raise ValueError if any frequency is negative
    # 3. raise ValueError if any frequency is above the Nyquist limit, Fs / 2
    # 4. (optional) warn if any frequency is outside human hearing, ~20-20000 Hz
    freqs = freqs[~np.isnan(freqs)]
    if np.any(freqs < 0):
        raise ValueError("Function contains negative frequencies")
    if np.any(freqs > Fs / 2):
        raise ValueError("Function cannot excede Nyquist limit of Fs / 2")
    if np.any(freqs < 20) or np.any(freqs > 20000):
        print("Function contains frequencies outside of the audible level")
    
    


def _sweep(freqs, Fs = 44100):
    """
    Purpose: CORE. Turn a time-varying frequency array into a wave array.
    in: freqs (1D array in Hz, one per sample), Fs (samples/s)
    out: 1D wave array, same length as freqs, values between -1 and 1
    """
    # TODO(human):
    # 1. work out the phase change over one sample, given the frequency at that sample
    # 2. accumulate those phase changes to get the phase at every sample
    # 3. take the sine of the phase
    # 4. return the wave
    # Check: a constant 440 Hz must match _pitch("A4", ...)
    freqs = np.concatenate([np.array([0]), freqs])
    freqs = np.nan_to_num(freqs)
    steps = (2*np.pi*freqs) / Fs
    phase = np.cumsum(steps)
    wave = np.sin(phase)
    wave = wave[:-1]
    return wave
#w = _sweep(_freq_samples(lambda t: 220 * t**2 - 220 * 2**t, 10))
#sd.play(0.2 * w, 44100); sd.wait()    


def _gaps(wave, freqs):
    """
    Purpose: silence the wave wherever the function has a break (np.nan).
    in: wave (1D array), freqs (1D array in Hz, same length, np.nan = gap)
    out: 1D wave array with zeros where freqs is np.nan
    """
    # TODO(human):
    # 1. find which samples have np.nan frequency (a True/False array)
    # 2. set the wave to 0 at those samples
    # 3. return the wave
    # Check: a gap of 0.5 s should give exactly 0.5 * Fs zero samples
    mask = np.isnan(freqs)
    wave[mask] = 0
    return wave



def _envelope(wave, attack, release, Fs = 44100):
    """
    Purpose: fade the amplitude in (attack) and out (release) to avoid clicks.
    in: wave (1D array), attack and release (s), Fs (samples/s)
    out: 1D wave array, same length, starting and ending at 0 amplitude
    """
    # TODO(human):
    # 1. convert attack and release from seconds to numbers of samples
    # 2. build an amplitude array of ones, the same length as wave
    # 3. make its first part rise from 0 to 1, and its last part fall from 1 to 0
    # 4. multiply wave by the amplitude array and return it
    n_a = round(attack * Fs)
    n_r = round(release * Fs)
    amp = np.ones(len(wave))
    if n_a + n_r > len(wave):
        raise ValueError("Attack and release are too large for resolution of function and sections will hence be inaudible")
    else:
        amp[:n_a] = np.linspace(0, 1, n_a)
        if n_r > 0:
            amp[-n_r:] = np.linspace(1, 0, n_r)
        wave = wave * amp
    return wave



def _harmony(funcs, duration, Fs = 44100):
    """
    Purpose: play several frequency functions at the same time (chords).
    in: funcs (list of functions), duration (s), Fs (samples/s)
    out: 1D wave array with peak amplitude <= 1
    """
    # TODO(human):
    # 1. for each func: _freq_samples -> _check_freqs -> _sweep -> _gaps
    # 2. add the resulting waves together, element by element
    # 3. rescale so the largest absolute value is at most 1
    # 4. return the combined wave
    # Check: 440 Hz + 880 Hz sounds like an octave and never exceeds 1
    if len(funcs) == 0:
        raise ValueError("Must input at least one function")
    wave_combined = 0
    for func in funcs:
        freqs = _freq_samples(func, duration, Fs = Fs)
        _check_freqs(freqs, Fs = Fs)
        wave = (_gaps(_sweep(freqs, Fs = Fs), freqs) / len(funcs))
        wave_combined += wave
    return wave_combined


def plot_function(funcs, duration, Fs = 44100):
    """
    Purpose: plot each frequency function against time.
    in: funcs (list of functions), duration (s), Fs (samples/s)
    out: a matplotlib figure; x = time (s), y = frequency (Hz) 
    """
    # TODO(human):
    # 1. make a figure and axes
    # 2. for each func: get its frequencies with _freq_samples, plot against time
    # 3. label both axes with units
    # 4. (optional) draw faint horizontal lines at the notes in pitch_dict
    # 5. show or save the figure
    # Check: 440 * 2**t should plot as a straight line on the log axis
    fig, ax = plt.subplots()
    x = np.arange(0, duration, 1 / Fs)
    for i, func in enumerate(funcs, start = 1):
        y = _freq_samples(func, duration, Fs = Fs)
        ax.plot(x, y, label = f"Function {i}")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Frequency (Hz)")
    ax.legend()
    return fig




def sing_function(funcs, duration, Fs = 44100, attack = 0.01, release = 0.01):
    """
    Purpose: the public entry point, like sing(): plot the functions, then play them.
    in: funcs (list of functions), duration (s), Fs (samples/s), attack and release (s)
    out: shows the plot and plays the sound
    """
    # TODO(human):
    # 1. plot the functions with plot_function
    # 2. build the combined wave with _harmony
    # 3. shape it with _envelope
    # 4. play it at Fs and wait until it finishes
    plot_function(funcs, duration, Fs = Fs)
    functions_sounds = _envelope(_harmony(funcs, duration, Fs = Fs), attack, release, Fs = Fs)
    sd.play(functions_sounds, Fs)
    plt.show()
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


    #sing(song_hard, Fs = 44100)

    # extension ----------------------------------

    melody = lambda t: np.where(t < 1, 440, np.where(t < 1.5, np.nan, 660))
    bass = lambda t: 220 + 9**t
    #sing_function([melody, bass], 2.5)

    trig = lambda t: 440 + 100*np.sin(2*np.pi*3*t)
    #sing_function([trig], 2.5)
    
    poly1 = lambda t: (((t-5)**2) - 4)**2 + 300
    poly2 = lambda t: 440 + 800*t*(t - 1)*(t - 2)
    poly3 = lambda t: 880 - 440*(t - 1)**2
    poly4 = lambda t: 220 + 220*(t - 1)**2
    #sing_function([poly3, poly4], 2)

    # jazz riff (written by the agent): a 2.5 s phrase in C blues
    C4, Eb4, E4 = pitch_dict["C4"], pitch_dict["Eb4/D#4"], pitch_dict["E4"]
    G4, Bb4, C5 = pitch_dict["G4"], pitch_dict["Bb4/A#4"], pitch_dict["C5"]

    def jazz_melody(t):
        conds = [t < 1/3,          # C4, long swing eighth
                 t < 0.5,          # Eb4 slides up to E4 (blue note)
                 t < 1.0,          # G4
                 t < 1.25,         # rest
                 t < 2.0,          # Bb4 with vibrato
                 t < 2.5]          # C5
        notes = [C4 + 0*t,
                 Eb4 + (E4 - Eb4) * (t - 1/3) / (0.5 - 1/3),
                 G4 + 0*t,
                 np.nan * t,
                 Bb4 + 6*np.sin(2*np.pi*5*t),
                 C5 + 0*t]
        return np.select(conds, notes, default=np.nan)

    # walking bass: one note per 0.5 s beat, 20 beats = 10 s (C7 -> F7 -> G7)
    bass_names = ["C3", "E3", "G3", "A3",   "Bb3/A#3", "A3", "G3", "E3",
                  "F3", "A3", "C4", "D4",   "Eb4/D#4", "D4", "C4", "A3",
                  "G3", "F3", "E3", "D3"]

    def jazz_bass(t):
        freqs = np.array([pitch_dict[n] for n in bass_names])
        beat = np.minimum((t / 0.5).astype(int), len(freqs) - 1)
        return freqs[beat]

    # melody phrase loops every 2.5 s over the bass
    #sing_function([lambda t: jazz_melody(t % 2.5), jazz_bass], 10)

    # Coltrane-changes study (written by the agent): original 1-2-3-5 arpeggios,
    # key centers B -> G -> Eb move down by major thirds, each set up by its dominant
    coltrane_runs = [["B4", "C#5/Db5", "Eb5/D#5", "F#5/Gb5"],        # Bmaj7 (up)
                     ["A4", "F#4/Gb4", "E4", "D4"],                  # D7    (down)
                     ["G4", "A4", "B4", "D5"],                       # Gmaj7 (up)
                     ["F5", "D5", "C5", "Bb4/A#4"],                  # Bb7   (down)
                     ["Eb4/D#4", "F4", "G4", "Bb4/A#4"],             # Ebmaj7 (up)
                     ["C#5/Db5", "Bb4/A#4", "Ab4/G#4", "F#4/Gb4"]]   # F#7 (down) -> back to B
    coltrane_notes = [n for run in coltrane_runs for n in run]

    def coltrane_melody(t):
        freqs = np.array([pitch_dict[n] for n in coltrane_notes])
        step = (t / 0.2).astype(int) % len(freqs)     # 0.2 s per note, loops
        return freqs[step]

    # bass plays each chord's root for 0.8 s (4 melody notes)
    coltrane_roots = ["B3", "D3", "G3", "Bb3/A#3", "Eb3/D#3", "F#3/Gb3"]

    def coltrane_bass(t):
        freqs = np.array([pitch_dict[n] for n in coltrane_roots])
        chord = (t / 0.8).astype(int) % len(freqs)
        return freqs[chord]

    # two times through the cycle: 24 notes x 0.2 s x 2 = 9.6 s
    #sing_function([coltrane_melody, coltrane_bass], 9.6)

    # house loop (written by the agent): Am -> F -> C -> G at 124 BPM, one chord per bar
    beat = 60 / 124            # seconds per beat
    bar = 4 * beat             # seconds per chord

    # pad voicings, one list per chord tone:  Am     F     C     G
    pad_low  = ["C4", "C4", "C4", "B3"]
    pad_mid  = ["E4", "F4", "E4", "D4"]
    pad_high = ["A4", "A4", "G4", "G4"]

    def chord_voice(names):
        freqs = np.array([pitch_dict[n] for n in names])
        return lambda t: freqs[(t / bar).astype(int) % 4]

    pad = [chord_voice(v) for v in (pad_low, pad_mid, pad_high)]

    # off-beat bass: silent on the beat, plays the chord root on the "and"
    def house_bass(t):
        roots = np.array([pitch_dict[n] for n in ["A3", "F3", "C3", "G3"]])
        f = roots[(t / bar).astype(int) % 4]
        offbeat = (t / beat) % 1 >= 0.5
        return np.where(offbeat, f, np.nan)

    # melody hook: one entry per eighth note, 8 per bar, "s" = rest
    hook = ["s", "E5", "s", "E5", "s", "D5", "C5", "s",      # Am
            "s", "C5", "s", "C5", "s", "A4", "C5", "s",      # F
            "s", "G5", "s", "G5", "s", "E5", "D5", "s",      # C
            "s", "D5", "s", "B4", "s", "D5", "E5", "s"]      # G

    def house_melody(t):
        freqs = np.array([np.nan if n == "s" else pitch_dict[n] for n in hook])
        step = (t / (beat / 2)).astype(int) % len(freqs)
        return freqs[step]

    # 3 pad voices + bass + melody, twice through the 4-bar loop
    sing_function(pad + [house_bass, house_melody], 2 * 4 * bar)

    