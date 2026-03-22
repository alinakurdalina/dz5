import random
import json
import string

name = f"{random.choice(['John', 'Alice', 'Bob', 'Mary', 'Charlie'])} {random.choice(['Doe', 'Smith', 'Johnson', 'Brown', 'Davis'])}"
age = random.randint(18, 65)
email = f"{name.lower().replace(' ', '.')}@example.com"
password_chars = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choice(password_chars) for _ in range(12))
user_data = {
    "name": name,
    "age": age,
    "email": email,
    "password": password
}

with open('user_data.json', 'w') as file:
    json.dump(user_data, file, indent=4)

with open('user_data.json', 'r') as file:
    loaded_user_data = json.load(file)
    print(json.dumps(loaded_user_data, indent=4))