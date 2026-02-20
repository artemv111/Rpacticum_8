s = input()
words = s.split()
for i in words:
    if words.count(i) == 2:
        print(i)
        break