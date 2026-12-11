with open("input.txt", "r") as f:
    s = [int(x) for x in f]
m = [31, 29 if len(s) == 366 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
i = 0
with open("output.txt", "w") as out:
    for d in m:
        avg = sum(s[i : i + d]) / d
        out.write(f"{avg}\n")
        i += d
