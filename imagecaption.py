import torch
import gradio as gr
from PIL import Image
import os
import tempfile
import subprocess
import sys

# Use a pipeline as a high-level helper
from transformers import pipeline

device = "cuda" if torch.cuda.is_available() else "cpu"

# Load image captioning model
caption_image = pipeline("image-to-text",
                model="Salesforce/blip-image-captioning-large", device=device)

# Install and import pyttsx3 for Windows TTS
def install_and_import_pyttsx3():
    try:
        import pyttsx3
        return pyttsx3
    except ImportError:
        print("Installing pyttsx3...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyttsx3"])
        import pyttsx3
        return pyttsx3

# Initialize TTS
try:
    pyttsx3 = install_and_import_pyttsx3()
    tts_engine = pyttsx3.init()
    
    # Configure TTS settings
    voices = tts_engine.getProperty('voices')
    if voices:
        tts_engine.setProperty('voice', voices[0].id)  # Use first available voice
    tts_engine.setProperty('rate', 150)    # Speed of speech
    tts_engine.setProperty('volume', 0.9)  # Volume level
    
    print("Windows TTS engine initialized successfully")
    tts_available = True
except Exception as e:
    print(f"TTS initialization failed: {e}")
    tts_engine = None
    tts_available = False

def generate_audio(text):
    """Generate audio using Windows built-in TTS"""
    if not tts_available or tts_engine is None:
        print("TTS not available")
        return None
        
    try:
        output_file = "tts_output.wav"
        
        # Remove old file if exists
        if os.path.exists(output_file):
            os.remove(output_file)
        
        # Generate speech and save to file
        tts_engine.save_to_file(text, output_file)
        tts_engine.runAndWait()
        tts_engine.stop()  # <-- Important: ensures event loop fully ends
        
        # Check if file was created successfully
        if os.path.exists(output_file) and os.path.getsize(output_file) > 0:
            print(f"Audio generated successfully: {output_file}")
            return output_file
        else:
            print("Audio file was not created or is empty")
            return None
            
    except Exception as e:
        print(f"Audio generation error: {e}")
        return None


def caption_my_image(pil_image):
    """Process image and return caption with optional audio"""
    try:
        # Generate caption for the image
        result = caption_image(inputs=pil_image)
        semantics = result[0]['generated_text']
        print(f"Generated caption: {semantics}")
        
        # Try to generate audio
        audio_file = generate_audio(semantics)
        
        if audio_file:
            return semantics, audio_file
        else:
            # Return text only if audio generation fails
            return semantics, None
            
    except Exception as e:
        print(f"Error in caption_my_image: {e}")
        return "Error generating caption", None

# Create Gradio interface
demo = gr.Interface(
    fn=caption_my_image,
    inputs=[gr.Image(label="Select Image", type="pil")],
    outputs=[
        gr.Textbox(label="Image Caption"), 
        gr.Audio(label="Audio Caption")
    ],
    title="Image Captioning with Audio",
    description="Upload an image to get a text caption and audio narration."
)

if __name__ == "__main__":
    demo.launch()
