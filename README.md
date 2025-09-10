# 🖼️ Image Captioning with Audio Narration  

A Generative AI project that uses **Salesforce’s BLIP model** to automatically generate captions for images and **pyttsx3** for text-to-speech narration. Built with **Python, PyTorch, Hugging Face, and Gradio**, it provides an interactive UI for both text and audio outputs.  

## 🚀 Features  
- 📸 **Automatic Image Captioning** using BLIP (Hugging Face).  
- 🔊 **Audio Narration** with Windows TTS (pyttsx3).  
- 🌐 **Interactive UI** built with Gradio.  
- ⚡ GPU acceleration support (if available).  

## 🛠️ Tech Stack  
- Python  
- PyTorch  
- Hugging Face Transformers (BLIP model)  
- Gradio  
- PIL  
- pyttsx3  

## 📂 Project Structure  
├── main.py # Main application file<br>
├── requirements.txt # Dependencies<br>
└── README.md # Project documentation<br>

## ⚙️ Installation  
1. Clone the repository:  
   ```bash
   git clone https://github.com/your-username/image-caption-audio.git
   cd image-caption-audio

2. Create a virtual environment (optional but recommended):
  - python -m venv venv
  - source venv/bin/activate   # On Linux/Mac
  - venv\Scripts\activate      # On Windows

3. Install dependencies:
   pip install -r requirements.txt

▶️ Usage
Run the app: python main.py

📸 Example
<img width="1917" height="863" alt="image" src="https://github.com/user-attachments/assets/3cd7d11f-ed8d-42dd-adf5-0c5ebe3cc915" />


📌 Future Improvements
- Support for multiple languages in TTS.
- Option to download captions and audio.
- Deploy on Hugging Face Spaces or Streamlit Cloud.

   

