import string
import secrets
def generate_password(length=16, is_uppercase=True, is_digits=True, is_symbols=True):
    if length<4:
        raise ValueError("Password lenght must be atleast 4 characters")
    lowercase=string.ascii_lowercase
    uppercase=string.ascii_uppercase if is_uppercase else ""
    digit=string.digits if is_digits else ""
    symbol=string.punctuation if is_symbols else ""
    all_character=lowercase+uppercase+digit+symbol
    if not all_character:
        raise ValueError("At least one charcter type must be selected")
    password=[]
    if is_uppercase:
        password.append(secrets.choice(uppercase))
    if is_digits:
        password.append(secrets.choice(digit))
    if is_symbols:
        password.append(secrets.choice(symbol))
    password.append(secrets.choice(lowercase))
    remaining_lenght=length-len(password)
    password+=[secrets.choice(all_character) for i in range(remaining_lenght)]

    secrets.SystemRandom().shuffle(password)
    return "".join(password)
if __name__=="__main__":
    print("Secure Password Generator Tool")

    user_input=input("Entre the password lenght(should be of 16 charcters)")
    if user_input.isdigit():
        pwd_len=int(user_input)
    else:
        print("Invalid input,lenght should be of 16 characters ")
        pwd_len=16

    include_upper=input("Include Uppercase letters? (y/n, default y):").lower()!="n"
    include_digits=input("Include Numbers? (y/n, default y):").lower()!="n"
    include_symbols=input("Include Symbols? (y/n, default y):").lower()!="n"
    secure_password=generate_password(pwd_len,include_upper,include_digits,include_symbols)
    print(f"Secured Password:{secure_password}")




    

