import weather_machine
from data_type import *
'''
This is the main file that runs the program
'''

def run_weather_main():
    '''This is the main function used to run the program'''
    weather_object, loc_attribution, weather_attribution = _create_weather_object()

    reverse_type, reverse_attribution = _get_reverse_dict(weather_object)
    weather_object.set_reverse(reverse_type)

    print(weather_object.get_target_string())
    print(weather_object.get_forcast_string())
    print(weather_object.get_location_string())
    for query in weather_object.get_weather_query_string():
        print(query)
    if loc_attribution == 1:
        print("**Forward geocoding data from OpenStreetMap")
    if weather_attribution == 1:
        print("**Reverse geocoding data from OpenStreetMap")
    if reverse_attribution == 1:
        print("**Real-time weather data from National Weather Service, United States Department of Commerce")



def _create_weather_object() -> tuple[weather_machine.WeatherMachine, int, int]:
    '''This creates a WeatherMachine Object'''
    target_location, loc_attribution = _get_target_location_dict()

    lat, long = _get_lat_long_points_weather(target_location)
    weather, weather_attribution = _get_weather_dict(lat, long)
    weather_query_list = _get_weather_query()

    weather_machine1 = weather_machine.WeatherMachine(target_location, weather, weather_query_list)

    return weather_machine1, loc_attribution, weather_attribution


def _get_target_location_dict() -> tuple[dict, int]:
    '''This gets the dictionary of the target location'''
    def get_target_location(target_list: list) -> str:
        '''Returns the location of the Target or the File path'''
        location_list = [target_list[index] for index in range(len(target_list)) if index >= 2]
        return " ".join(location_list)


    target_location = input().split()
    target_type = target_location[1]
    target = get_target_location(target_location)
    loc_attribution = 0

    target_object = None
    if target_type == "FILE":
        target_object = FilePath()
    elif target_type == "NOMINATIM":
        target_object = API()
        loc_attribution = 1

    return target_object.set_target(target), loc_attribution


def _get_weather_dict(lat: float, long: float) -> tuple[dict, int]:
    '''This gets the weather dictionary'''
    weather = input().split()
    weather_type = weather[1]

    weather_object = None
    weather_parameter = None
    weather_attribution = 0
    if weather_type == "FILE":
        weather_object = FilePath()
        weather_parameter = weather[-1]
    elif weather_type == "NWS":
        weather_object = API()
        weather_parameter = lat, long
        weather_attribution = 1

    return weather_object.set_weather(weather_parameter), weather_attribution


def _get_reverse_dict(weather_object: weather_machine) -> tuple[dict, int]:
    '''This gets the reverse dictionary'''
    reverse = input().split()
    reverse_type = reverse[1]

    reverse_object = None
    reverse_parameter = None
    reverse_attribution = 0
    if reverse_type == "FILE":
        reverse_object = FilePath()
        reverse_parameter = reverse[-1]
    elif reverse_type == "NOMINATIM":
        reverse_object = API()
        reverse_parameter = weather_object
        reverse_attribution = 1


    return reverse_object.set_reverse(reverse_parameter), reverse_attribution



def _get_weather_query() -> list[str]:
    '''This prompts the user for the queries till they stop'''
    weather_query_list = []
    while True:
        weather_query = input()
        if weather_query == "NO MORE QUERIES":
            break
        weather_query_list.append(weather_query)

    return weather_query_list


def _get_lat_long_points_weather(target_location: dict):
    '''this gives the lat and long points of the target location'''
    lat = target_location["lat"]
    long = target_location["lon"]
    return lat, long


if __name__ == '__main__':
    run_weather_main()