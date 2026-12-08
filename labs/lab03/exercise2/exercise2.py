def find_station(station,station_name):
    for i in range(len(station)):
        if station[i] == station_name:
           return i
    return -1

def count_stops(station, start_station, end_station):
    start_point = find_station(station, start_station)
    end_point = find_station(station, end_station)

    if start_point == -1 or end_point == -1:
        return -1
    return (end_point - start_point)


