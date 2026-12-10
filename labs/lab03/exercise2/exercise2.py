# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations, name):
    for i in range(len(stations)):
        if stations[i] == name:
            return i
    return -1


def count_stops(stations, start, end):
    start_index = find_station(stations, start)
    end_index = find_station(stations, end)

    if start_index == -1 or end_index == -1:
        return -1
    return abs(end_index - start_index)
stations = ["Central", "Marina", "Bukit", "Orchard", "Sentosa"]

print(count_stops(stations, "Marina", "Sentosa"))
print(count_stops(stations, "Marina", "Unknown"))