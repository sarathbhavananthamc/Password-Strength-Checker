password = input("Enter your Password: ")

length = len(password)

has_upper = False
has_lower = False
has_number = False
has_special = False

special = "!@#$%^&*()_+-=[]{}|;:',.<>?/"

for letter in password:

    if letter.isupper():
        has_upper = True

    elif letter.islower():
        has_lower = True

    elif letter.isdigit():
        has_number = True

    elif letter in special:
        has_special = True


score = 0

if length >= 8:
    score += 1

if has_upper:
    score += 1

if has_lower:
    score += 1

if has_number:
    score += 1

if has_special:
    score += 1


print("\nPassword Analysis")
print("--------------------")
print("Length:", length)
print("Uppercase:", has_upper)
print("Lowercase:", has_lower)
print("Number:", has_number)
print("Special Character:", has_special)
print("Score:", score)

if score <= 2:
    print("Password Strength: Weak")

elif score <= 4:
    print("Password Strength: Medium")

else:
    print("Password Strength: Strong")