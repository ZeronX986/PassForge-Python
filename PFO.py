import os
import shutil
folder = "Security_Passwords"
os.makedirs(folder, exist_ok = True)
F = os.listdir(".")
for files in F:
    if files.startswith("d") and files.endswith(".json"):
        shutil.move(files, "Security_Passwords/")
