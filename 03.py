w = ""
with open("input.txt", "r") as f:
    for s in f:
        s = s.strip("\n")
        if s:
            w += s[0]

with open("output.txt", "w") as out:
     out.write(w)
