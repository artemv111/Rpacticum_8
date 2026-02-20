s = input()
m = 0
ch = 0
for i in s:
    if i == ' ':
        ch += 1
        if ch > m:
            m=ch
    else:
        ch=0
print(m)

