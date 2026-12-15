# Lab 04 Exercise 1: Above the Class Average
def count_above_average(mark):
    passed = []

    if len(mark) == 0:
        return 0

    score = sum(mark) / len(mark)

    for item in mark:
        if item > score:
            passed.append(item)

    return len(passed)
