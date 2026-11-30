import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt

sample_rate, audio = wavfile.read("recordings/heartbeat.wav")
if audio.ndim == 2:
    audio = audio.mean(axis=1)

low_cutoff = 20
high_cutoff = 150

sos = butter(
    4,
    [low_cutoff, high_cutoff],
    btype="bandpass",
    fs=sample_rate,
    output="sos"
)

filtered_audio = sosfiltfilt(sos, audio)

print("Sample rate:", sample_rate, "Hz")
print("Number of samples:", len(audio))
print("Duration:", len(audio) / sample_rate, "seconds")

time = np.arange(len(audio)) / sample_rate

plt.figure(figsize=(12, 5))
plt.plot(time, audio)

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Heartbeat Recording")

plt.grid()


plt.figure(figsize=(12, 5))
plt.plot(time, filtered_audio)

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Filtered Heartbeat Recording")

plt.grid()
plt.show()