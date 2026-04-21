# 📚 Study Buddy Quiz Generator

A Python app that uses AI to generate quiz questions on any topic.
Built as my first AI-powered project while studying for my AAS in AI Software Engineering.

## What it does
- Takes any history topic as input
- Uses the Groq AI API to generate 3 quiz questions with answers
- Prints them clearly in the terminal

## What I learned building this
- Setting up a Python virtual environment
- Installing and using third party libraries with pip
- Making API calls to an AI model
- Reading and debugging error messages
- Working with environment variables and API keys
- Switching between AI APIs when quota limits are hit
- Managing virtual environments on Mac
- Using Git for version control
- The importance of managing API keys securely

## How to run it
1. Clone this repo
2. Create a virtual environment: `python3 -m venv .venv`
3. Activate it: `source .venv/bin/activate`
4. Install dependencies: `pip install groq`
5. Get a free API key at console.groq.com
6. Replace YOUR_GROQ_API_KEY_HERE in the script with your key
7. Run: `python3 study_buddy.py`
   
## Built with
- Python 3.14
- Groq API
- LLaMA 3.3 70B model
