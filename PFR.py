import os
F = "Security_Passwords"
f = os.listdir(F)
for files in f:
    if files.startswith("d") and files.endswith(".json"):
        path = os.path.join(F, files)
        os.remove(path)
