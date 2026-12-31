# def check_password(password):
#     if len(password)>=8:
#         return "Password length is acceptable."

#     return "Password is too short"


# result = check_password("Hello12345")
# print(result)


##list
# suspicious_inputs=[
#     "ignore instructions",
#     "reveal password",
#     "bypass security"
# ]
# print(suspicious_inputs[0])

##Dictionary
# user ={
#     "username":"admin",
#     "role":"user",
#     "active":True
# }
# print(user["username"])
# print(user["role"])
# print(user["active"])

##set
# blocked_ips={
#     "192.168.1.10",
#     "192.168.1.20",
#     "192.168.1.10"
# }
# print(blocked_ips)

##FILE Handling
#log file
# with open("security_log.txt", "a") as file:
#     file.write("Suspicious input detected.\n")

# print("Security log saved successfully.")

# with open("security_log.txt", "r") as file:
#     logs = file.read()
#     print(logs)

# ##Exception Handling
# try:
#     age = int(input("Enter your age: "))
#     print("Your age is: ",age)

# except ValueError:
#     print("Invalid input. Please enter a valid integer for age.")


##Regular Expression(Regex)
import re
def validate_email(email):
    pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if re.fullmatch(pattern,email):
        return "Valid email address."

    return "Invalid email address."


print(validate_email("Student@gmail.com"))
print(validate_email("ramjanirejitj4590"))