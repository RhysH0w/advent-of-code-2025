def part1():
    dialPoint = 50
    tally = 0
    with open("day1.input") as f:
        for line in f:
            direction = line[0]
            number = int(line[1:])
            
            if direction == 'L':
                number *= -1
            dialPoint = (dialPoint + number) % 100
            
            if dialPoint == 0:
                tally += 1
    print(tally)

def part2():
    dialPoint = 50
    tally = 0
    with open("day1.input") as f:
        for line in f:
            direction = line[0]
            number = int(line[1:])

            if direction == 'L':
                for i in range(number):
                    dialPoint -= 1
                    if dialPoint == 0:
                        tally += 1
                    dialPoint = dialPoint % 100
            else:
                for i in range(number):
                    dialPoint += 1
                    if dialPoint % 100 == 0:
                        tally += 1
                    dialPoint = dialPoint % 100
    print(tally)

part2()
