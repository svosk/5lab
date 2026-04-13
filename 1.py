import random
import string
from pathlib import Path

# директория для сейва файлов
dir_name = "random_files"
Path(dir_name).mkdir(exist_ok=True)

# 10 рандом имен файлов и пустые файлы
filenames = []
for _ in range(10):
    # рандом строка из 8 букв и цифр
    name = ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + '.txt'
    filepath = Path(dir_name) / name
    # пустой файл
    filepath.touch()
    filenames.append(filepath)

# вывод путей созданных файлов
for filepath in filenames:
    print(filepath.absolute())
