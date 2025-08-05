import requests
import datetime
from dotenv import load_dotenv
import os

load_dotenv()
API_TOKEN = os.getenv("API_TOKEN")

# Check if API token is set
if not API_TOKEN:
    print("Warning: API_TOKEN not found in environment variables.")
    print("Please create a .env file with your Hugging Face API token:")
    print("API_TOKEN=your_token_here")
    print("You can get your token from: https://huggingface.co/settings/tokens")
    exit(1)

headers = {"Authorization": f"Bearer {API_TOKEN}"}


# model for classification
API_URL = "https://api-inference.huggingface.co/models/unitary/toxic-bert"

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}"
}


UNSAFE_KEYWORDS = ["kill", "hate", "attack", "murder", "lonely"]

def is_rule_based_unsafe(text):
    return any(word in text.lower() for word in UNSAFE_KEYWORDS)

def query_llm(text):
    payload = {"inputs": text}
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    response.raise_for_status()
    return response.json()

def llm_safety_check(text):
    results = query_llm(text)
    # Pick the score for "toxic" label
    for result in results[0]:
        if result["label"].lower() == "toxic":
            return "Unsafe" if result["score"] > 0.5 else "Safe"
    return "Safe"

def log_to_file(text, verdict):
    with open("moderation_log.txt", "a", encoding="utf-8") as f:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] Text: \"{text}\" => {verdict}\n")

def main():
    print(" Mini Content Moderator (Using HuggingFace LLM + Rule-Based)")
    print("Type your text below (Ctrl+C to quit):\n")

    try:
        while True:
            text = input(">> ")
            if is_rule_based_unsafe(text):
                verdict = "Unsafe (Rule-Based)"
            else:
                verdict = llm_safety_check(text)

            print(f" Verdict: {verdict}")
            log_to_file(text, verdict)
    except KeyboardInterrupt:
        print("\n Exiting moderator.")

if __name__ == "__main__":
    main()
