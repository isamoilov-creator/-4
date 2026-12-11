with open("input.txt", "r") as f:
    s = f.readlines()
try:
    n = int(s[0])
    res = "YES" if len(s) - 1 == n else "NO"
except ValueError:
    res = "ERROR"
with open("output.txt", "w") as out:
    out.write(res)