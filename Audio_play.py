import pygame

def play_audio_with_pygame(audio_file_path):
    try:
        # Initialize the pygame library
        pygame.init()

        # Create a pygame mixer
        pygame.mixer.init()

        # Load the audio file
        pygame.mixer.music.load(audio_file_path)

        # Play the audio file
        pygame.mixer.music.play()

        # Wait for the audio to finish playing
        while pygame.mixer.music.get_busy():
            continue

        # Clean up and quit pygame
        pygame.quit()
    except Exception as e:
        print(f"Error: {e}")

# Example usage:
audio_file = "C:/Users/panka/Desktop/hackout_2023/marathi_1_recorded_audio.flac"
play_audio_with_pygame(audio_file)

# Updated on 2025-02-01 17:09:47

# Updated on 2025-02-01 20:10:09

# Updated on 2025-02-01 22:46:06

# Updated on 2025-02-09 18:42:44

# Updated on 2025-02-28 20:45:23

# Updated on 2025-03-03 13:11:43

# Updated on 2025-03-18 15:16:32

# Updated on 2025-04-02 12:51:36

# Updated on 2025-04-06 14:09:42

# Updated on 2025-04-13 10:19:45

# Updated on 2025-04-13 21:55:33

# Updated on 2025-04-25 11:06:18

# Updated on 2025-04-28 20:51:33

# Updated on 2025-01-24 13:59:31

# Updated on 2025-01-28 14:30:19

# Updated on 2025-01-28 15:46:10

# Updated on 2025-01-31 18:43:09

# Updated on 2025-02-23 17:33:30

# Updated on 2025-03-01 11:48:54

# Updated on 2025-03-04 17:43:53

# Updated on 2025-03-07 11:51:18

# Updated on 2025-03-07 22:41:18

# Updated on 2025-04-02 12:11:37

# Updated on 2025-04-05 21:08:33

# Updated on 2025-04-23 19:41:35
