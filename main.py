import telebot
import time

bot = telebot.TeleBot("")

@bot.message_handler(commands=['start'])
def start(m):
    mess = bot.send_message(m.chat.id, "Привет я бот модератор")
    time.sleep(2)
    bot.delete_message(m.chat.id, mess.message_id)

@bot.message_handler()
def delete(m):
    try:
        text = m.text.split()
        for i in text:
            if i.lower() == "реклама" or "http":
                bot.delete_message(m.chat.id, m.message_id)
                mess = bot.send_message(m.chat.id, "Реклама запрещена в этом чате")
                time.sleep(5)
                bot.delete_message(m.chat.id, mess.message_id)
            else:
                pass
    except Exception as e:
        print("ERROR: ", e)


bot.polling(non_stop=True)
