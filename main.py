import google.generativeai as genai

# Konfigurasi API Key
genai.configure(api_key="AIzaSyBTJbQkgH8WdcJnxFdeeVRYLBsK0ZaaLCw")  

# Pilih model
model = genai.GenerativeModel("models/gemini-2.5-flash")

def generate_text(prompt: str):
    response = model.generate_content(prompt)
    return response.text