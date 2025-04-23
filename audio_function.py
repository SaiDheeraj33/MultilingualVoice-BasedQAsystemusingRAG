import sounddevice as sd
import soundfile as sf
import numpy as np

def record_and_save_audio(sample_rate, duration, output_path):
    # Record audio
    print("Recording audio...")
    audio_data = sd.rec(int(sample_rate * duration), samplerate=sample_rate, channels=1)
    sd.wait()

    # Save the audio data to the specified output path
    sf.write(output_path, audio_data, sample_rate)

    return output_path

# Updated on 2025-01-18 17:46:52

# Updated on 2025-02-01 20:06:15

# Updated on 2025-02-07 21:56:37

# Updated on 2025-02-28 13:32:33

# Updated on 2025-03-04 19:13:41

# Updated on 2025-03-23 16:21:16

# Updated on 2025-04-02 10:52:57

# Updated on 2025-04-02 13:53:49

# Updated on 2025-04-02 18:56:48

# Updated on 2025-04-02 19:33:32

# Updated on 2025-04-07 15:52:21

# Updated on 2025-04-07 21:10:11

# Updated on 2025-04-12 09:18:11

# Updated on 2025-04-12 12:07:10

# Updated on 2025-04-12 14:05:40

# Updated on 2025-04-13 11:07:44

# Updated on 2025-04-13 17:16:59

# Updated on 2025-04-16 10:01:06

# Updated on 2025-04-16 21:11:19

# Updated on 2025-04-25 14:03:23

# Updated on 2025-04-28 16:20:15

# Updated on 2025-01-24 16:06:19

# Updated on 2025-02-05 17:27:33

# Updated on 2025-02-21 16:15:31

# Updated on 2025-02-23 10:17:35

# Updated on 2025-03-25 15:45:31

# Updated on 2025-04-09 10:00:19

# Updated on 2025-04-09 21:59:36

# Updated on 2025-04-21 14:04:26

# Updated on 2025-04-23 14:48:44
