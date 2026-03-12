import os
import google.generativeai as genai
from datetime import datetime
from dotenv import load_dotenv

# 1. Setup & Authentication
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def run_ai_automation(user_input):
    try:
        print(f"--- Sending input to Gemini (Free Tier)... ---")
        
        # 2. Initialize the model (Gemini 2.5 Flash is free and fast)
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # 3. Generate the response
        response = model.generate_content(user_input)
        ai_message = response.text
        
        # 4. Save to File
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"response_{timestamp}.txt"
        
        with open(filename, "w", encoding="utf-8") as file:
            file.write(f"USER INPUT: {user_input}\n")
            file.write("-" * 20 + "\n")
            file.write(f"AI RESPONSE:\n{ai_message}")
            
        print(f"--- Success! Saved to {filename} ---")
        return ai_message

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    text_to_process = input("Enter text for the AI: ")
    run_ai_automation(text_to_process)