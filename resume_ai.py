import webbrowser

print("Paste your resume below (press Enter twice when done):\n")

resume = ""
while True:
    line = input()
    if line == "":
        break
    resume += line + "\n"

# Create prompt
prompt = f"""
Analyze this resume and provide:
1. Strengths
2. Weaknesses
3. Missing skills
4. Suggestions

Resume:
{resume}
"""

print("\nOpening AI tool in browser...\n")

# Open ChatGPT
webbrowser.open("https://chat.openai.com/")

print("👉 Copy this prompt and paste in ChatGPT:\n")
print(prompt)