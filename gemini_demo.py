import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables")

genai.configure(api_key=api_key)

def generate_text():
    try:
        # Initialize the model (using gemini-2.5-flash)
        model_name = 'gemini-2.5-flash'
        model = genai.GenerativeModel(model_name)

        # Define the prompt
        prompt = "what are the best ingrediants for hair growth?"
        
        print(f"Prompt: {prompt}\n")
        print("Generating response...\n")

        # Generate content
        response = model.generate_content(prompt)
        
        # Print the response
        print("Response from Gemini:")
        print(response.text)

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    generate_text()
