from django.shortcuts import render
from django.http import HttpResponse
import requests

# Create your views here.

API_URL = "http://127.0.0.1:8000/api"

def films01(request):                                 #  /films01
    s2 = "<h2>Приложение 'films'</h2>"
    s3 = "<h3>Страница '/films01' - начало просмотра фильмов</h3>"
    print(f"films01(request) ===> {s2 + s3}")
    return HttpResponse(s2 + s3)


def test_api_command(request):
    print(f"1)  test_api !")
    data = {
        "user_id": 123,
        "username": 'test_api',
    }
    print(f"2)  test_api data={data}")
    # response = requests.post(API_URL + "/test/", json=data)
    s3 = API_URL + "/test/"
    print(f"3)  s3 = {s3}")

    # response = requests.post(API_URL + "/test/")
    # response = requests.post(s3)
    # print(f"4)  response.status_code = {response.status_code}")
    # print(response.text)
    # bot.send_message(message.chat.id,"test OK!")
    s_res = s3 + "   OK"
    return HttpResponse(s_res)
