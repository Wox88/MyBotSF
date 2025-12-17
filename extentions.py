import requests
import json
import telebot.types
import unit

class APIException(Exception):
    pass

class ValuteConverter(Exception):
    @staticmethod
    def revision(message: telebot.types.Message):
        base, quote, amount = message.text.split(' ')
        if type(amount) == float:
            return APIException('Ошибка: неверное число.')
        elif base == quote:
            return APIException('Ошибка: невозможно перевести одинаковые валюты.')
        elif not base in unit.valutes or not quote in unit.valutes:
            return APIException('Ошибка: валюта не найдена.')
        else:
            return None


class WorkAPI:
    def __init__(self):
        pass

    def return_of_valutes(self):
        return unit.valutes

    def get_price(self, base, quote, amount):
        r = requests.get(f'https://v6.exchangerate-api.com/v6/59c4edbabb3a1bdae7fd52d7/pair/{unit.valutes[base]}/{unit.valutes[quote]}/{amount}')
        text = f'{json.loads(r.content)['target_code']}: {json.loads(r.content)['conversion_result']}'
        if amount == float(amount):
            text = APIException('Ошибка: неверное число.')
        return text