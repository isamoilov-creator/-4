with open("input.txt", "r") as f, open("output.txt", "w") as out:
    for s in f:
        s = s.strip("\n")
        if len(s) > 20:
            out.write(s + "\n")
