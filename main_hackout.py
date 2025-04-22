import json
from audio_function import record_and_save_audio
from audio_cleaning import transcribe_audio
from llama2_text_2_text import setup_and_run_llm
from mbart_translator import translate_text
from text_to_speech_in_any_language import generate_audio
from Audio_play import play_audio_with_pygame
import config_hi
from config_hi import config
# Load parameters from the configuration file
# with open("config.json", "r") as config_file:
  #   config = json.load(config_file)

# Audio settings
audio_settings = config["audio_settings"]
# output_path = record_and_save_audio(audio_settings["sample_rate"], audio_settings["duration"], audio_settings["output_path"])
output_path=config["audio_settings"]["output_path"]
# language code in which we are taking input
language_input=audio_settings["language_input"]
# Language model settings
llm_settings = config["llm_settings"]
model_id = llm_settings["model_id"]

# query = config["query"]

# Translation settings
translation_settings = config["translation_settings"]
output_file_path = translation_settings["output_file_path"]
target_language_code = translation_settings["target_language_code"]


# Continue with the rest of your code as before
transcription = transcribe_audio(output_path, language_input)
answer = setup_and_run_llm(transcription)
translated_text = translate_text(answer, target_language_code)
generate_audio(translated_text, output_file_path)


# Updated on 2025-01-29 12:32:01

# Updated on 2025-02-09 21:41:55

# Updated on 2025-02-20 09:31:02

# Updated on 2025-02-28 21:36:59

# Updated on 2025-03-03 14:47:40

# Updated on 2025-03-09 19:06:32

# Updated on 2025-03-09 20:28:28

# Updated on 2025-03-09 22:53:30

# Updated on 2025-03-18 20:09:17

# Updated on 2025-03-29 10:49:25

# Updated on 2025-04-02 10:07:12

# Updated on 2025-04-02 21:14:24

# Updated on 2025-04-25 21:29:13

# Updated on 2025-01-22 20:33:56

# Updated on 2025-02-15 10:58:59

# Updated on 2025-03-06 19:16:18

# Updated on 2025-03-07 09:20:58

# Updated on 2025-03-20 14:57:32

# Updated on 2025-03-31 12:37:23

# Updated on 2025-03-31 15:23:00

# Updated on 2025-03-31 19:24:46

# Updated on 2025-04-03 11:59:52

# Updated on 2025-04-03 22:19:45

# Updated on 2025-04-05 09:05:05

# Updated on 2025-04-07 19:14:00

# Updated on 2025-04-22 19:37:56

# Updated on 2025-04-22 22:45:26
