a = input().split()

for n in range(len(a) - 1):
    x = a[n][-1].lower()
    y = a[n + 1][0].lower()

    if x != y:
        if n % 2 == 0:
            print("Вася")
        else:
            print("Петя")
        break
else:
    if len(a) % 2 == 1:
        print("Петя")
    else:
        print("Вася")