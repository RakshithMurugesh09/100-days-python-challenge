import os, re

root = r"C:\Users\Rakshith.Murugesh\PycharmProjects\100-days-python-challenge"

for name in os.listdir(root):
    m = re.fullmatch(r"Day_(\d+)", name)
    if m and os.path.isdir(os.path.join(root, name)):
        new = f'Day{m.group(1)}'