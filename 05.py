with open("input.txt", "r") as f:
    s = f.readlines()
try:
    a = int(s[0])
    b = int(s[1])
    c = int(s[2])
    res = str(a / b + c)
except ZeroDivisionError:
    res = "division by 0"
except ValueError:
    res = "data error"
with open("output.txt", "w") as out:
    out.write(res)
