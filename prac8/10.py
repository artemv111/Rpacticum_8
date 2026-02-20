s = input()
words = s.split()
for i in words[1:]:
    if i != words[0] and len(set(i)) == len(i):
        print(i)
