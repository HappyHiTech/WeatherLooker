def _to_celsius(fahrenheit: float):
    '''helper function that helps convert Fahrenheit into cellists'''
    return (fahrenheit - 32) * 5 / 9

class AirValue:
    def __init__(self, scale: str, length: int, limit: str):
        self.scale = scale
        self.length = length
        self.limit = limit


    def get_string(self, period: dict):
        '''returns the value of a period'''
        return float(period['temperature'])

    def get_final_value(self, time: str, value: float):
        '''returns the final value to print out'''
        if self.scale == "C":
            value = _to_celsius(value)
        return f"{time} {value:.04f}"

class FeelsValue:
    def __init__(self, scale: str, length: int, limit: str):
        self.scale = scale
        self.length = length
        self.limit = limit

    def get_string(self, period: dict):
        '''returns the value of a period'''
        return self._calculate_feels_like(period)

    def get_final_value(self, time: str, value: float):
        '''returns the final value to print out'''
        if self.scale == "C":
            value = _to_celsius(value)
        return f"{time} {value:.04f}"

    def _calculate_feels_like(self, period: dict):
        '''helper method that helps calculate the feels like temp'''
        temp = float(period['temperature'])
        humidity = float(period['relativeHumidity']['value'])
        wind_speed = float(period['windSpeed'].split()[0])

        index = temp
        if temp >= 68:
            index = (
                -42.379 +
                (2.04901523 * temp) +
                (10.14333127 * humidity) -
                (0.22475541 * temp * humidity) -
                (0.00683783 * temp ** 2) -
                (0.05481717 * humidity ** 2) +
                (0.00122874 * temp ** 2 * humidity) +
                (0.00085282 * temp * humidity ** 2) -
                (0.00000199 * temp ** 2 * humidity ** 2)
            )
        elif temp <= 50 and wind_speed > 3:
            index = (
                35.74 +
                (0.6215 * temp) +
                (-35.75 * wind_speed ** 0.16) +
                (0.4275 * temp * wind_speed ** 0.16)
            )
        return index

class HumValue:
    def __init__(self, length: int, limit: str):
        self.length = length
        self.limit = limit

    def get_string(self, period: dict):
        '''returns the value of a period'''
        return float(period['relativeHumidity']['value'])

    def get_final_value(self, time: str, value: float):
        '''returns the final value to print out'''
        return f"{time} {value:.04f}%"


class WindValue:
    def __init__(self, length: int, limit: str):
        self.length = length
        self.limit = limit

    def get_string(self, period: dict):
        '''returns the value of a period'''
        return float(period['windSpeed'].split()[0])

    def get_final_value(self, time: str, value: float):
        '''returns the final value to print out'''
        return f"{time} {value:.04f}"

class PrecipValue:
    def __init__(self, length: int, limit: str):
        self.length = length
        self.limit = limit

    def get_string(self, period: dict):
        '''returns the value of a period'''
        return float(period['probabilityOfPrecipitation']['value'])


    def get_final_value(self, time: str, value: float):
        '''returns the final value to print out'''
        return f"{time} {value:.04f}%"
