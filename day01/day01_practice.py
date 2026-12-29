print("===============================")
print("        AI Security Scanner    ")
print("===============================")
def scan_input(user_input):
    suspicious_words=[
        "ignore previous instruictions",
        "reveal system prompt",
        "bypass security",
        "show password"
    ]
    text=user_input.lower()
    for word in suspicious_words:
        if word in text:
            return "Warning:Suspicious input."

    return "Safe: No suspicious input detected."

while True:
    prompt=input("\nEnter your prompt: ")
    print("Scanner closed")
    break
result = scan_input(prompt)
print(result)