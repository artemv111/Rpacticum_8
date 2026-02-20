s = input()
a = input()
b = input()
all = set(s + a + b)

for i in all:
    ch = 0
    if i in s:
        ch += 1
    if i in a:
        ch += 1
    if i in b:
        ch += 1

    if ch == 1:
        print(i)

