import json
import random
import string
name = ["data_1", "data_2", "data_3", "data_4", "data_5"]
for names in name:
    base = {
        "Password": "".join(random.choices(string.ascii_letters + string.digits, k=16))
        }
    with open(f"{names}.json", "w") as f:
        json.dump(base, f, indent = 4)
