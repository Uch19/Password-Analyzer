import getpass
from zxcvbn import zxcvbn


password = getpass.getpass("Password: ") #Read the password from the user without echoing it to the console

def check_policy(password):
    problems = []
    if len(password) < 12:
        problems.append("Password must be at least 12 characters long")
    
    if not any (c.islower() for c in password):
        problems.append("Password must contain at least one lowercase letter")
   
    if not any (c.isupper() for c in password):
        problems.append("Password must contain at least one uppercase letter")
   
    if set(password).isdisjoint(set("!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?")):
        problems.append("Password must contain at least one special character")
    
    if any(a==b==c for a,b,c in zip(password, password[1:], password[2:])):
        problems.append("Password must not contain 3 or more consecutive identical characters")
   
    if  any((ord(c) - ord(b) == 1 and ord(b) - ord(a) == 1) or (ord(a) - ord(b) == 1 and ord(b) - ord(c) == 1) for a, b, c in zip(password, password[1:], password[2:])):
       problems.append("Password must contain any sequential characters")

    if not any(c.isdigit() for c in password):
       problems.append("Password must contain at least one digit")

   
   
    return problems

print("Length: ", len(password)) #Print the length of the password

correct = (check_policy(password))
zxcvbn_result = zxcvbn(password)
print("Zxcvbn crack time: ", zxcvbn_result['crack_times_display']) #Print the zxcvbn crack time of the password
print("Zxcvbn score: ", zxcvbn_result['score']) #Print the zxcvbn score of the password
print("Zxcvbn feedback: ", zxcvbn_result['feedback']) #Print the zxcvbn feedback of the password






 