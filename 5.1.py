import random
import string
from pathlib import Path

def generate_name():
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(8)) + '.txt'

dir_path = Path(input("Введите путь к директории: "))
dir_path.mkdir(exist_ok=True)

for _ in range(10):
    file_path = dir_path / generate_name()
    file_path.touch()
    print(file_path.absolute())