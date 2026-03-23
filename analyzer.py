import openai

def analyze_log(log):
    prompt = f"Analyze this error log and suggest fix: {log}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response['choices'][0]['message']['content']

with open("../logs/app.log", "r") as f:
    logs = f.read()

print(analyze_log(logs))
