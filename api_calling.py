from google import genai
from dotenv import load_dotenv
import os
from gtts import gTTS
import io


#load environment variable
load_dotenv()

my_api_key = os.getenv("Gemini_API_KEY")

#initializing a client
client = genai.Client(api_key = my_api_key)

# Note generator
def note_generator(images):
    prompt = """Summarize the images as a note format at maximum 100 words, 
    do not make unnecessary word, highlight the important markdown"""
    
    response = client.models.generate_content(
        model = "gemini-flash-latest",
        contents = [images, prompt]
        )
    
    return response.text

def audio_transcription(text):
    speech = gTTS(text, lang = 'en', slow = False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

def quiz_generator(images, difficulty):
    prompt = f"Generate 3 quizes based on the {difficulty} level.Make sure to add makedown to differentiate the difficulty level."
    
    response = client.models.generate_content(
        model = "gemini-flash-latest",
        contents = [images, prompt]
        )
    
    return response.text