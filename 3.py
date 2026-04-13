import random
import string
import json

first_names = ["anna", "maria", "sasha", "olga", "dmitry", "ivan", "misha", "petya"]
last_names = ["smirnova", "egorova", "miheeva", "yakovlev", "makarov", "petrova", "sidorov"]

name = f"{random.choice(first_names)} {random.choice(last_names)}"
age = random.randint(18, 65)
email = f"{name.lower().replace(' ', '.')}{random.randint(10,99)}@example.com"

password_chars = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choices(password_chars, k=12))

# json-file
user_data = {
    "name": name,
    "age": age,
    "email": email,
    "password": password
}

# save
with open("user.json", "w", encoding="utf-8") as f:
    json.dump(user_data, f, indent=4, ensure_ascii=False)

# read
with open("user.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)
    print(json.dumps(loaded_data, indent=4, ensure_ascii=False))
