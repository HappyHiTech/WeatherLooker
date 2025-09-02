import sys

from api_handling import *
import weather_machine
'''
This module stores two classes, FilePath and API. These are used to help with
ducktyping 
'''
class FilePath:
    def set_target(self, target: str) -> dict:
        '''Opens the file named target and returns a json file. Errors if missing'''
        try:
            with open(target, "r") as file:
                return json.load(file)[0]
        except FileNotFoundError:
            self._handle_file_failure(target, "MISSING")
            sys.exit(1)


    def set_weather(self, weather: str) -> dict:
        '''Opens the file named weather and returns a json file. Errors if missing'''
        try:
            with open(weather, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            self._handle_file_failure(weather, "MISSING")
            sys.exit(1)


    def set_reverse(self, reverse: str) -> dict:
        '''Opens the file named reverse and returns a json file. Errors if missing'''
        try:
            with open(reverse, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            self._handle_file_failure(reverse, "MISSING")
            sys.exit(1)


    def _handle_file_failure(self, file_path: str, error_type: str):
        '''This is the print statements for when an error occurs'''
        print("FAILED")
        print(file_path)
        print(error_type)

class API:
    def set_target(self, target: str) -> dict | tuple[str, str]:
        '''This uses the api to get the dictionary of the target'''
        url = url_nominatim_search(target)
        info_dict = get_result_nominatim(url)[0]

        return info_dict

    def set_weather(self, location: tuple[float, float]):
        '''This uses the api to get the dictionary of the weather'''
        lat, long = location

        url = url_nws_period(lat, long)
        info_dict = get_result_NWS(url)

        office, grid_x, grid_y = self._get_office_information(info_dict)

        url = url_nws_grid(office, grid_x, grid_y)
        return get_result_NWS(url)

    def set_reverse(self, weather_object: weather_machine):
        '''This uses the api to get the dictionary of the reverse nomination'''
        lat, long = self._get_lat_long_reverse(weather_object)

        url = url_nominatim_reverse(lat, long)
        return get_result_nominatim(url)


    def _get_office_information(self, data_dict: dict) -> tuple:
        ''''This is a helper method that helps gets the office, grid_x, and grid_y'''
        office = data_dict['properties']['cwa']
        grid_x = data_dict['properties']['gridX']
        grid_y = data_dict['properties']['gridY']
        return office, grid_x, grid_y

    def _get_lat_long_reverse(self, weather_object: weather_machine) -> tuple[float, float]:
        '''This is a helper method that helps gets the lat and long used for the reverse'''
        lat_list = []
        long_list = []
        for coord in weather_object.weather["geometry"]["coordinates"][0]:
            lat = float(coord[1])
            long = float(coord[0])
            if lat not in lat_list:
                lat_list.append(lat)
            if long not in long_list:
                long_list.append(long)

        lat_average = weather_object._calc_average(lat_list)
        long_average = weather_object._calc_average(long_list)
        return lat_average, long_average