import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

sample_rate, audio = wavfile.read("recordings/heartbeat.wav")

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
plt.show()