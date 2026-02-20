count = 1

while True:
    ticket = input()

    if len(ticket) % 2 == 0:
        sum1 = 0
        sum2 = 0

        for i in range(len(ticket) // 2):
            sum1 += int(ticket[i])

        for i in range(len(ticket) // 2, len(ticket)):
            sum2 += int(ticket[i])

        if sum1 == sum2:
            print(count)
            break

    count += 1