with open("input.txt", "r") as f:
    s = f.readlines()
with open("input.txt", "w") as out:
    for x in s:
        if x.strip() != "100":
            out.write(x)
