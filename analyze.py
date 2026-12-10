import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt, find_peaks
from tkinter import Tk, filedialog, messagebox

root = Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select a heartbeat recording",
    filetypes=[(".WAV files", "*.wav")]
)

sample_rate, audio = wavfile.read(file_path)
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

print("About to find peaks")

peaks, properties = find_peaks(
    filtered_audio,
    distance=int(0.4 * sample_rate),
    height=4000,
    prominence=3000
)

print("Finished finding peaks")
print("Number of detected peaks:", len(peaks))

peak_times = peaks / sample_rate
beat_intervals = np.diff(peak_times)
average_interval = np.mean(beat_intervals)
bpm = 60 / average_interval
print ("Average time between beats:", average_interval, "seconds")
print("Heart rate:", bpm, "BPM")

messagebox.showinfo(
    "Heartbeat Analysis",
    f"Detected beats: {len(peaks)}\n"
    f"Average interval: {average_interval:.3f} seconds\n"
    f"Heart rate: {bpm:.2f} BPM"
)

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

plt.plot(time[peaks], filtered_audio[peaks], "x")

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Filtered Heartbeat Recording with Detected Peaks")

plt.grid()
plt.show()