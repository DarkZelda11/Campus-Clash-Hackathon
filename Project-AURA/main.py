import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env file
load_dotenv()  

# Retrieve Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# Gemini API Call
client = genai.Client(api_key=api_key)

# Check for API Key
if not api_key:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

print("AURA is now online")
print("Type 'Exit' to shut down Aura")


# Main loop for user interaction
while True:
    user_input = input("\nYou:")
    if user_input.lower() == "exit":
        print("AURA: Shuting down.")
        break

# Request from gemini
    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = user_input
)
    
# Print response
    print("\nAURA:", response.text)