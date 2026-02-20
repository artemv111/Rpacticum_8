import keyword

name = input()

if name.isidentifier() and not keyword.iskeyword(name):
    print("Можетм")
else:
    print("Не может")