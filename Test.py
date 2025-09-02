temp = []
while True:
    x = input().lower()
    if x == "stop":
        break
    temp.append(x)

print(sorted(temp))