def find_station(stations, station_name):
    """Returns the index of station_name in stations, or -1 if not found."""
    if station_name in stations:
        return stations.index(station_name)
    return -1

def count_stops(stations, start_station, end_station):
    """Returns the number of stops between two stations, or -1 if either is missing."""
    start_index = find_station(stations, start_station)
    end_index = find_station(stations, end_station)
    
    # Return -1 if either station was not found
    if start_index == -1 or end_index == -1:
        return -1
        
    return abs(end_index - start_index)
