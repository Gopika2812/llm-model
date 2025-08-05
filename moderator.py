import requests
import datetime
import sys
from dotenv import load_dotenv
import os

load_dotenv()
API_TOKEN = os.getenv("API_TOKEN")

# Check if API token is set
if not API_TOKEN:
    print("❌ Error: API_TOKEN not found in environment variables.")
    print("📝 Please create a .env file with your Hugging Face API token:")
    print("   API_TOKEN=your_token_here")
    print("🔗 Get your token from: https://huggingface.co/settings/tokens")
    sys.exit(1)

headers = {"Authorization": f"Bearer {API_TOKEN}"}

# Model for classification
API_URL = "https://api-inference.huggingface.co/models/unitary/toxic-bert"

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}"
}

# Enhanced list of unsafe keywords
UNSAFE_KEYWORDS = [
    "kill", "hate", "attack", "murder", "lonely", "suicide", "death",
    "violence", "abuse", "harass", "threat", "racist", "sexist",
    "discriminate", "bully", "intimidate", "terror", "bomb", "weapon"
]

def is_rule_based_unsafe(text):
    """Check if text contains unsafe keywords"""
    text_lower = text.lower()
    found_keywords = [word for word in UNSAFE_KEYWORDS if word in text_lower]
    return len(found_keywords) > 0, found_keywords

def query_llm(text):
    """Query the HuggingFace API for toxicity classification"""
    try:
        payload = {"inputs": text}
        response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"⚠️  API Error: {e}")
        return None
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return None

def llm_safety_check(text):
    """Check text safety using LLM"""
    results = query_llm(text)
    if results is None:
        return "Error (API unavailable)"
    
    # Pick the score for "toxic" label
    for result in results[0]:
        if result["label"].lower() == "toxic":
            toxicity_score = result["score"]
            return "Unsafe" if toxicity_score > 0.5 else "Safe"
    return "Safe"

def log_to_file(text, verdict, keywords=None):
    """Log moderation decisions to file"""
    try:
        with open("moderation_log.txt", "a", encoding="utf-8") as f:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"[{timestamp}] Text: \"{text}\" => {verdict}"
            if keywords:
                log_entry += f" (Keywords: {', '.join(keywords)})"
            f.write(log_entry + "\n")
    except Exception as e:
        print(f"⚠️  Warning: Could not write to log file: {e}")

def print_banner():
    """Print application banner"""
    print("=" * 60)
    print("🚀 Hate Speech Detection System")
    print("   Using HuggingFace LLM + Rule-Based Filtering")
    print("=" * 60)
    print("💡 Type your text below (Ctrl+C to quit)")
    print("📊 All decisions are logged to moderation_log.txt")
    print("-" * 60)

def main():
    """Main application loop"""
    print_banner()

    try:
        while True:
            try:
                text = input("\n>> ").strip()
                
                if not text:
                    continue
                
                # Rule-based check first
                is_unsafe, keywords = is_rule_based_unsafe(text)
                
                if is_unsafe:
                    verdict = "Unsafe (Rule-Based)"
                    print(f"🔴 Verdict: {verdict}")
                    if keywords:
                        print(f"🚨 Detected keywords: {', '.join(keywords)}")
                else:
                    # LLM check if rule-based passes
                    verdict = llm_safety_check(text)
                    if verdict == "Unsafe":
                        print(f"🔴 Verdict: {verdict}")
                    elif verdict == "Safe":
                        print(f"🟢 Verdict: {verdict}")
                    else:
                        print(f"⚠️  Verdict: {verdict}")
                
                # Log the decision
                log_to_file(text, verdict, keywords if is_unsafe else None)
                
            except KeyboardInterrupt:
                print("\n\n👋 Exiting moderator. Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error processing input: {e}")
                continue
                
    except KeyboardInterrupt:
        print("\n\n👋 Exiting moderator. Goodbye!")

if __name__ == "__main__":
    main()
