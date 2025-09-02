import json
from datetime import datetime, timezone
import calculates

'''
This modules stores the WeatherMachine class that computes all the output, including the target,
forecast, reverse, and the queries.
'''


class WeatherMachine:

    def __init__(self,  target: dict, weather: dict, weather_query: list):
        self.target = target
        self.weather = weather
        self.weather_query = weather_query
        self.reverse = None

    def set_reverse(self, reverse):
        '''This sets the reverse'''
        self.reverse = reverse

    def get_target_string(self) -> str:
        '''This returns the target String for the output'''
        return f"TARGET {self._get_lat()} {self._get_long()}"

    def get_forcast_string(self) -> str:
        '''This returns the forcast String for the output'''
        return f"FORECAST {self._get_forecast_lat()} {self._get_forecast_long()}"

    def get_location_string(self) -> str:
        '''This returns the reverse location for the output'''
        return self.reverse["display_name"]

    def get_weather_query_string(self) -> list[str]:
        '''This gathers all the query and returns the outputs for each query input'''
        weather_query_list = []
        for line in self.weather_query:
            query = line.split()
            limit = query[-1]
            length = int(query[-2])
            query_obj = None

            if query[1] == "AIR":
                query_obj = calculates.AirValue(query[2], length, limit)
            elif query[1] == "FEELS":
                query_obj = calculates.FeelsValue(query[2], length, limit)
            elif query[0] == "HUMIDITY":
                query_obj = calculates.HumValue(length, limit)
            elif query[0] == "WIND":
                query_obj = calculates.WindValue(length, limit)
            elif query[0] == "PRECIPITATION":
                query_obj = calculates.PrecipValue(length, limit)
            else:
                pass
            weather_query_list.append(self.query_template(query_obj))

        return weather_query_list

    def query_template(self, query_obj):
        '''This is a template used to find the calculates of each query'''
        if query_obj.limit == "MAX":
            query = 0
        else:
            query = float('inf')

        time = self.weather["properties"]["periods"][0]['startTime']
        for period_index in range(query_obj.length):
            try:
                period = self.weather["properties"]["periods"][period_index] #the key in the dict depending on what we are trying to find

                period_query = query_obj.get_string(period) #The value that we need from the period

                if (query_obj.limit == "MAX" and period_query > query) or (
                        query_obj.limit == "MIN" and period_query < query):
                    time = period['startTime']
                    query = period_query
            except IndexError:
                break

        time = self._convert_to_UTC(time)

        return query_obj.get_final_value(time, query)


    def _get_forecast_lat(self) -> str:
        '''This is a helper method that helps with getting the lat for the forecast'''
        lat_list = []
        for coord in self.weather["geometry"]["coordinates"][0]:
            lat = float(coord[1])
            if lat not in lat_list:
                lat_list.append(lat)

        lat_average = self._calc_average(lat_list)
        return f"{abs(lat_average)}/{self._get_dir(lat_average, 'lat')}"


    def _get_forecast_long(self) -> str:
        '''This is a helper method that helps gets the long for the forecast'''
        long_list = []
        for coord in self.weather["geometry"]["coordinates"][0]:
            long = float(coord[0])
            if long not in long_list:
                long_list.append(long)

        long_average = self._calc_average(long_list)
        return f"{abs(long_average)}/{self._get_dir(long_average, 'long')}"


    def _get_lat(self) -> str:
        '''This is a helper method that helps gets the lat of the target'''
        latitude = float(self.target['lat'])
        return f"{abs(latitude)}/{self._get_dir(latitude, 'lat')}"


    def _get_long(self):
        '''This is a helper method that helps gets the lat of the target'''
        longitude = float(self.target['lon'])
        return f"{abs(longitude)}/{self._get_dir(longitude, 'long')}"


    def _get_dir(self, num: float, direction_type: str) -> str:
        '''THis is a helper method that helps the direction of a lat or long'''
        if direction_type == "lat":
            if num >= 0:
                return "N"
            return "S"
        if num >= 0:
            return "E"
        return "W"


    def _calc_average(self, num_list: list) -> float:
        '''This is a helper method that help compute average in a list'''
        return sum(num_list) / len(num_list)


    def _convert_to_UTC(self, date: str) -> str:
        '''This converts time into utc 00:00'''
        dt = datetime.fromisoformat(date)
        dt = dt.astimezone(timezone.utc)
        return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


