import telebot
import extentions
import unit

bot = telebot.TeleBot(unit.TOKEN)

@bot.message_handler(commands=['start', 'help'])
def start(message: telebot.types.Message):
    text='Для начала работы введите команду в следующем формате:\n<имя валюты><пробел>'\
'<имя валюты в которую вы хотите перевести><пробел>'\
'<колличество валюты>'\
'\nДля получения курсов всех валют введите </values>'
    bot.reply_to(message, text)

@bot.message_handler(commands=['values'])
def list_of_valutes(message: telebot.types.Message):
    cel = extentions.WorkAPI()
    val = cel.return_of_valutes()
    text = 'Доступные валюты'
    for valute in val.keys():
        text = '\n'.join((text, valute))
    bot.reply_to(message, text)

@bot.message_handler(content_types=['text'])
def convert_of_valute(message: telebot.types.Message):
    if len(message.text.split(' ')) == 3:
        if not extentions.ValuteConverter.revision(message):
            values = message.text.split(' ')
            base, quote, amount = values
            a = extentions.WorkAPI()
            b = a.get_price(base, quote, amount)
            bot.send_message(message.chat.id, b)
        else:
            bot.send_message(message.chat.id, f'{extentions.ValuteConverter.revision(message)}')
    else:
        bot.send_message(message.chat.id, f'{extentions.APIException('Ошибка: слишком много параметров.')}')

bot.polling()