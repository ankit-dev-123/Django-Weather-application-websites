import requests
from django.shortcuts import render
from django.conf import settings

def index(request):
    city = request.GET.get('city', 'New York')
    weather_data = None
    error_message = None

    if city:
        api_key = settings.WEATHER_API_KEY
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data.get('cod') == 200:
                weather_data = {
                    'city': data['name'],
                    'country': data['sys']['country'],
                    'temperature': round(data['main']['temp'], 1),
                    'feels_like': round(data['main']['feels_like'], 1),
                    'description': data['weather'][0]['description'].capitalize(),
                    'icon': data['weather'][0]['icon'],
                    'wind_speed': round(data['wind']['speed'], 2),
                    'humidity': data['main']['humidity'],
                }
            else:
                error_message = data.get('message', 'City not found or some other error occurred.')
        except requests.exceptions.RequestException as e:
            error_message = f"{e}"
        except Exception as e:
            error_message = f"{e}"

    context = {
        'weather_data': weather_data,
        'error_message': error_message,
        'city_searched': city,
    }
    return render(request, 'weather_app/index.html', context)