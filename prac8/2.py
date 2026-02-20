s = input()
m = 1
ch = 1
for i in range(len(s)-1):
    if s[i]==s[i+1]:
        ch += 1
        if ch > m:
            m=ch
    else:
        ch=0
print(m)