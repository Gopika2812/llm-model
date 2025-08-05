# Hate Speech Detection using HuggingFace LLM

A Python-based content moderation system that uses both rule-based filtering and HuggingFace's toxic-bert model to detect hate speech and toxic content in text.

## 🎯 Objective

This project provides a robust content moderation solution that:
- **Rule-based filtering** for immediate detection of unsafe keywords
- **LLM-powered classification** using HuggingFace's toxic-bert model
- **Real-time logging** of all moderation decisions
- **Easy setup and deployment**

## 🚀 Features

- ✅ **Dual Detection System**: Combines rule-based and AI-powered classification
- ✅ **Real-time Processing**: Instant feedback on text safety
- ✅ **Comprehensive Logging**: All decisions logged with timestamps
- ✅ **Easy Configuration**: Simple environment variable setup
- ✅ **Error Handling**: Robust error handling for API failures

## 🤖 LLM and API Used

- **Model**: `unitary/toxic-bert`
- **Platform**: HuggingFace Inference API
- **Model URL**: https://huggingface.co/unitary/toxic-bert
- **Classification**: Toxic vs Non-toxic content detection

## 📋 Requirements

- Python 3.7+
- `requests` module
- `python-dotenv` module
- HuggingFace API token

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Gopika2812/hate_speech.git
   cd hate_speech
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   ```

4. **Edit `.env` file** and replace `your_huggingface_token_here` with your actual HuggingFace API token.

## 🔧 Setup

1. **Get your HuggingFace API token**:
   - Visit: https://huggingface.co/settings/tokens
   - Create a new token
   - Copy the token

2. **Configure the environment**:
   ```bash
   # Edit .env file
   API_TOKEN=your_actual_token_here
   ```

3. **Run the moderator**:
   ```bash
   python moderator.py
   ```

## 📊 Input and Output

The system processes text input and provides safety verdicts:

- **Safe**: Content passes both rule-based and LLM checks
- **Unsafe (Rule-Based)**: Contains flagged keywords
- **Unsafe**: LLM detects toxic content

![Demo Screenshot](image.png)

## 📝 Usage Examples

```bash
>> Hello, how are you?
Verdict: Safe

>> I hate everyone
Verdict: Unsafe (Rule-Based)

>> This is a toxic message
Verdict: Unsafe
```

## 📁 Project Structure

```
hate_speech/
├── moderator.py          # Main moderation script
├── requirements.txt      # Python dependencies
├── .env.example         # Environment template
├── .gitignore          # Git ignore file
├── README.md           # This file
├── moderation_log.txt  # Log file (generated)
└── image.png          # Demo screenshot
```

## 🔍 How It Works

1. **Rule-Based Check**: Scans for predefined unsafe keywords
2. **LLM Classification**: If rule-based check passes, sends text to HuggingFace API
3. **Decision Making**: Combines both results for final verdict
4. **Logging**: Records all decisions with timestamps

## 📈 Logging

All moderation decisions are automatically logged to `moderation_log.txt` with timestamps:

```
[2024-01-15 14:30:25] Text: "Hello world" => Safe
[2024-01-15 14:30:30] Text: "I hate you" => Unsafe (Rule-Based)
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

**Gopika2812** - [GitHub Profile](https://github.com/Gopika2812)

---

⭐ **Star this repository if you find it helpful!**