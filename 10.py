m = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def days(dt):
    d, mo = map(int, dt.split("."))
    return sum(m[:mo - 1]) + d
with open("input.txt", "r") as f:
    s = f.readlines()
cur = days(s[0])
with open("output.txt", "w") as out:
    for line in s[2:]:
        num, dt = line.split()
        if cur - days(dt) > 3:
            out.write(num + "\n")
