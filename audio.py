import sounddevice as sd
import soundfile as sf
import numpy as np

# Set the audio recording parameters
sample_rate = 16000  # Sample rate in Hz
duration = 10  # Recording duration in seconds
output_filename = "marathi_2_recorded_audio.flac"

# Record audio
print("Recording audio...")
audio_data = sd.rec(int(sample_rate * duration), samplerate=sample_rate, channels=1)
sd.wait()

# Save the recorded audio in FLAC format
sf.write(output_filename, audio_data, sample_rate)

print(f"Audio recorded and saved as {output_filename}")


# Updated on 2025-01-18 20:32:43

# Updated on 2025-01-21 11:15:17

# Updated on 2025-02-01 12:36:28

# Updated on 2025-02-07 16:04:56

# Updated on 2025-02-19 09:30:10

# Updated on 2025-02-20 12:54:42

# Updated on 2025-02-22 22:03:45

# Updated on 2025-02-28 20:49:18

# Updated on 2025-03-03 18:56:12

# Updated on 2025-03-05 14:24:24

# Updated on 2025-03-15 17:02:53

# Updated on 2025-03-18 11:30:03

# Updated on 2025-04-02 19:42:37

# Updated on 2025-04-02 22:11:54

# Updated on 2025-04-13 11:40:36

# Updated on 2025-01-24 12:16:50

# Updated on 2025-01-24 16:11:24

# Updated on 2025-01-31 15:38:41

# Updated on 2025-02-05 13:06:06

# Updated on 2025-02-05 21:08:13

# Updated on 2025-02-05 22:19:39

# Updated on 2025-02-08 11:36:23

# Updated on 2025-02-08 17:16:07

# Updated on 2025-02-17 14:41:14

# Updated on 2025-02-21 14:47:03

# Updated on 2025-02-23 09:33:43

# Updated on 2025-02-23 19:35:34

# Updated on 2025-03-01 15:01:49

# Updated on 2025-03-31 12:10:20

# Updated on 2025-04-02 20:32:40

# Updated on 2025-04-06 12:25:00

# Updated on 2025-04-23 17:29:27
