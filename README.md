# heartbeat-analyzer
Python program that analyzes heartbeat recordings and calculates BPM.

## How to Use

1. Open `analyze.exe`
2. Select a `.wav` recording
3. View the BPM and graphs

## How It Works

- Filters the audio from 20–150 Hz
- Detects heartbeat peaks
- Calculates the average time between beats
- Converts the interval to BPM

**BPM = 60 / average time between beats**
