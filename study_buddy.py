from groq import Groq

client = Groq(api_key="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")

def generate_quiz(topic):
    prompt = f"""Create 3 quiz questions about "{topic}" from American History since World War II.
    For each question, provide the answer.
    Format it clearly and number each question."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# Main program
print("=== Study Buddy Quiz Generator ===")
topic = input("Enter a history topic: ")
print("\nGenerating your quiz...\n")
quiz = generate_quiz(topic)
print(quiz)