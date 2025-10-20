import os
import tempfile

def play_text(text):
    with tempfile.NamedTemporaryFile(suffix=".wav") as temp_file:
        temp_filename = temp_file.name
        os.system(f'echo "{text}" | piper-tts -m Downloads/ne_NP-google-medium.onnx --output_file {temp_filename}')

text = "के छ त"
play_text(text)
