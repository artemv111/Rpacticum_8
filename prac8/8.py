s = input()
w = s.split()
s = sorted(w, key=len)
print(' '.join(s))