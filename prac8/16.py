s = input()
count = 0

for c in s:
    if c == '(':
        count += 1
    elif c == ')':
        count -= 1

    if count < 0:
        print("Неправильно")
        break
else:
    if count == 0:
        print("Правильно")
    else:
        print("Неправильно")