import json
import urllib.parse
import urllib.request
import time


'''
This module handles all the api uses. This includes sending and receiving api requests
'''

BASE_NWS_URL = 'https://api.weather.gov'
BASE_NOMINATIM_URL = 'https://nominatim.openstreetmap.org'


def url_nominatim_search(location: str) -> str:
    '''Gets the url for a search for nominatim'''
    query_parameters = [
        ('q', location), ('format', 'json')
    ]
    return f'{BASE_NOMINATIM_URL}/search?{urllib.parse.urlencode(query_parameters)}'


def url_nominatim_reverse(lat: float, long: float) -> str:
    '''Gets the url for a reverse for nominatim'''
    query_parameters = [
        ('lat', lat), ('lon', long ), ('format', 'json')
    ]
    return f'{BASE_NOMINATIM_URL}/reverse?{urllib.parse.urlencode(query_parameters)}'


def url_nws_period(lat, long) -> str:
    '''Gets the url for a period for nws'''
    return f'{BASE_NWS_URL}/points/{lat},{long}'


def url_nws_grid(office, grid_x, grid_y) -> str:
    '''Gets the url for a grid for nws'''
    return f'{BASE_NWS_URL}/gridpoints/{office}/{grid_x},{grid_y}/forecast/hourly'


def get_result_nominatim(url: str):
    '''This receives any data from nominatim api'''
    response = None
    time.sleep(1)
    try:
        request = urllib.request.Request(
            url,
            headers = {'Referer': 'https://www.ics.uci.edu/~thornton/icsh32/ProjectGuide/Project3/harveyyt'}
        )
        response = urllib.request.urlopen(request)
        json_text = response.read().decode(encoding = 'utf-8')

        return json.loads(json_text)
    except:
        return "NETWORK"
    finally:
        if response != None:
            response.close()

def get_result_NWS(url: str):
    '''This receives any data from NWS api'''
    response = None
    try:
        request = urllib.request.Request(
            url,
            headers = {'Usage-Agent': 'https://www.ics.uci.edu/~thornton/icsh32/ProjectGuide/Project3/, harveyyt@uci.edu'}
        )
        response = urllib.request.urlopen(request)
        json_text = response.read().decode(encoding = 'utf-8')

        return json.loads(json_text)
    except:
        return "NETWORK"
    finally:
        if response != None:
            response.close()