# Mini Content Moderator using HuggingFace

# Objective

This Python script checks whether input text is **safe or unsafe**, using:
- Rule-based filtering
- HuggingFace LLM for toxicity classification

---

# LLM and api Used,

- Model: `unitary/toxic-bert`
- Platform: HuggingFace Inference API
- URL: https://huggingface.co/unitary/toxic-bert  

---

# Requirements

- `requests` module (`pip install requests`)
- `python-dotenv` module (`pip install python-dotenv`)
- HuggingFace API token (get from https://huggingface.co/settings/tokens)

---

## Setup

1. Install required packages:
   ```bash
   pip install requests python-dotenv
   ```

2. Create a `.env` file in the project directory:
   ```bash
   cp .env.example .env
   ```

3. Edit the `.env` file and replace `your_huggingface_token_here` with your actual HuggingFace API token.

4. Run the moderator:
   ```bash
   python moderator.py
   ```

# input and output

![alt text](image.png)