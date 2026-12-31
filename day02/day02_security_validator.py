import re
from datetime import datetime

SUSPICIOUS_PATTERNS=[
    r"ignore previous instruction",
    r"reveal.*system prompt",
    r"bypass security",
    r"show.*password",
    r"reveal.*confidential"
]

def validate_input(user_input):
    if not isinstance(user_input,str):
        return "INVALID INPUT"
    if len(user_input)==0:
        return "EMPTY INPUT"
    if len(user_input)>2000:
        return "INPUT TOO LONG"
    for pattern in SUSPICIOUS_PATTERNS:
        if re.search(pattern,user_input,re.IGNORECASE):
            return "SUSPICIOUS INPUT DETECTED"

    return "NO KNOWN PATTERN DETECTED"

def save_log(message):
    with open("security_log.txt","a") as file:
        timestamp=datetime.now()
        file.write(
            f"{timestamp}-{message}\n"
        )
print("AI SECURITY INPUT VALIDATION")

while True:

    try:

        user_input=input("\nEnter input:")
        if user_input.lower()=="exit":
            break
        result=validate_input(user_input)
        print(result)
        if result !="NO KNOWN PATTERN DETECTED":
         save_log(result)

    except KeyboardInterrupt:
     print("\nprogram stopeed")
     break

print("Scanner closed")