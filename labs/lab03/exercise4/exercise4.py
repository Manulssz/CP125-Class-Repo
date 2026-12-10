# Lab 03 Exercise 4: Weather Trend Analyzer
def has_warming_trend(temps):
    for i in range(len(temps) - 2):
        if temps[i] < temps[i + 1] and temps[i + 1] < temps[i + 2]:
            return True
    return False
temps = [25, 27, 29, 28, 30, 32, 31]
print(has_warming_trend(temps))