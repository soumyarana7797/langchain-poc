import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# Load environment variables
load_dotenv()

# Verify API key is present
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY not found in environment variables")

def run_langchain_demo():
    try:
        print("Initializing LangChain with Gemini...")
        
        # Initialize the ChatGoogleGenerativeAI model
        # using gemini-2.5-flash as verified previously
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.7,
            max_tokens=None,
            timeout=None,
            max_retries=2,
            # other params...
        )

        prompt_text = "What is the capital of France?"
        print(f"Prompt: {prompt_text}\n")
        
        messages = [
            HumanMessage(content=prompt_text),
        ]

        print("Generating response via LangChain...\n")
        
        # Invoke the model
        response = llm.invoke(messages)
        
        print("Response from Gemini (LangChain):")
        print(response.content)

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    run_langchain_demo()
