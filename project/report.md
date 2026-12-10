# Project report (two pages, due Wed Dec 9)

Copy to `report.md` and fill in. Must match what you showed us in the oral exam.

## 1. What the project does

Three or four sentences. What question, what data, what the code produces.

What do various math functions sound like, compared to how they look plotted, and can music be made with them, like a contrived digital audio workspace? My program takes a lits of functions, plots them, and plays them where the value of the function at each time grid (which is 1 / Fs) is one step to a cummalitvely summed phase. The sine of the phase is the frequency that is played.

## 2. How it works

The main steps, in order, with the function or file that does each one. One figure, labeled.

1. sing_function is called with a list of functions, with a duration, attack and release
2. plot_function plots the functions on one figure with multiple functions, the x series step size is 1 / Fs, and the y values for each sample are taken from _freq_samples. A legend is created with the functions labeled 1 to n, and axis labeled.
3. _harmony is called, which first checks if there are functions in the list, and for each function, calls _freq_samples (which just grabs each y value for every x which is the same x series mentioned earlier and returns those values ot an array), then runs the _check_freqs "test" which is a function on the _freq_samples array that checks if any frequencies are negative, above the Nyquist limit (> Fs / 2), and if they are outside the limit of hearing, and if so raises an error that stops everything, not quietly. Then for each function, if the tests pass, a wave array is created, which first calls _sweep which does the step, then phase, then frequency calculations, mentioned in #1, which returns an array of frequencies. _gaps is called on this frequency array which checks for gaps by looking for nan and sets those to 0. Finally, each of these waves that have been created are divided by the number of functions, and summed together into a new array where the amplitude can never excede 1. 
4. Envelope is called on this combined wave array to add the attack and release, which is just a function that creates a mask of amplitudes that ascend of 0 to 1, and 1 to 0, based on the attack and release lengths given to it. 
5. The final product is played and told to wait until it is finished, which will play it while the plot window is open, and keep the plot open after. Closing the plot will not stop the sound. 
![A House Beat Visualized as Functions](plot1.png)



## 3. Results

What came out, with one figure or table. What it means physically. What its limitations are.

What comes outis techinically nothing, unless you edit the code to save the figures, but the sound will not be saved with them. The product of this program is only the temporary sound that is played with the plot when the file is run. I guess that is one major limitation then, is that the sound is not saved. If I wanted to share these works, without showing someone in person, or having them run the file on their computer, then I would want to save the product as an mp4 file with the plot and audio. Another major limitation is that it can only take functions that are entirely positive, and within the frequency constraints of hearing and the sample rate. This is a limitation of the frequency being true to the function, and the frequency needing to be true to life. Another possible limitation is that it can only take functions with one variable, so n dimensional functions are not represented here. I think visualizing a 3d graph with audio would be cool, it would probably require some calculus.
![A Simple Combination of Polynomial Functions](plot2.png)

## 4. The extension

What you built beyond the base, how far it got, what you would do next.

What I have been describing so far has been entirely the extension. The base was very simple so I did not feel the need explain it. Here are some ideas of what I would want to do next:
1. work on the timbre so that I can represent different instruments based on their complex harmonic components
2. make the envelope function apply to anywhere there is silence followed by sound, or vice versa
3. at least 3d functions
4. save the plot and sound together in an mp4
5. be more lenient on the true to frequency nature of the functions, so that they can be scaled instead, and can represent negative values, to open up the oppurtunity for move complex stuff
6. make it do the reverse, song to functions, would require fourier analysis which is something I find really cool

## 5. AI-use log (graded)
**I recorded all of this in another md file that I will submit with everything**
For the project as a whole:

[text](AI_use_project.md)

- What you asked the agent for, in stages.
- What you wrote or changed by hand.
- What the agent got wrong and how you found out. Be specific: the line, the symptom, the check that caught it.
- One thing you understand now that you did not before. (I did not answer this question precisely in the AI use note)
    I learned a lot about wave phases and how they are the components of the frequencies I ended up representing. I also learned about how stubborn Claude is when it comes to trying to transcribe copyrighted songs, which is a good thing in my opinion.
Attach your exported transcripts.

[text](session1_nov17.txt)
[text](session2_nov29.txt)
[text](session3_nov30.txt)
[text](session4_dec1.txt)
[text](session5_dec8.txt)