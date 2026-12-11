import os
os.makedirs("simple", exist_ok=True)
with open("input.txt", "r") as f:
    s = f.readlines()
with open("simple/output.txt", "w") as out:
    out.writelines(s[1::2])
