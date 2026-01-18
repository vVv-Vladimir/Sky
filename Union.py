import mirconfig
import sqlite3

import telebot
import time
from telebot import types

bot = telebot.TeleBot(mirconfig.token)
#global admid
#admid = mirconfig.admin_ids

@bot.message_handler(commands=['start'])
def start(message):
  userid = message.from_user.id
  bot.send_message(message.chat.id, {userid})
  bot.send_message(message.chat.id, 'Это твой Telegram ID! Сейчас я проверю наличие твоего личного кабинета.')
  message_to_edit = bot.send_message(message.chat.id, '🌥️')
  time.sleep(3)
  db = sqlite3.connect('users.db')
  cur = db.cursor()
  cur.execute("""CREATE TABLE IF NOT EXISTS user (
       userid integer,
       artist integer,
       bitmaker integer,
       painter integer,
       videomaker integer
    )""")
  db.commit()
  cur.close()
  db.close()

  db = sqlite3.connect('users.db')
  cur = db.cursor()
  cur.execute(f'SELECT userid FROM user WHERE userid = "{userid}"')
  if cur.fetchone() is None:
      cur.execute(f"INSERT INTO user VALUES (?, ?, ?, ?, ?)", (userid, 0, 0, 0, 0))
  db.commit()
  cur.close()
  db.close()
  
  #БД Исполнителя
  db = sqlite3.connect('artists.db')
  cur = db.cursor()
  cur.execute("""CREATE TABLE IF NOT EXISTS artist (
       userid integer,
       name text,
       info text,
       url text,
       call text
    )""")
  db.commit()
  cur.close()
  db.close()
  
  
  #БД Аранжировщика/Битмаря
  db = sqlite3.connect('bitmakers.db')
  cur = db.cursor()
  cur.execute("""CREATE TABLE IF NOT EXISTS bit (
       userid integer,
       name text,
       info text,
       url text,
       call text
    )""")
  db.commit()
  cur.close()
  db.close()
  
  
  #БД Художник
  db = sqlite3.connect('painters.db')
  cur = db.cursor()
  cur.execute("""CREATE TABLE IF NOT EXISTS paint (
       userid integer,
       name text,
       info text,
       url text,
       call text
    )""")
  db.commit()
  cur.close()
  db.close()
  
  
  #БД Монтаж
  db = sqlite3.connect('videomakers.db')
  cur = db.cursor()
  cur.execute("""CREATE TABLE IF NOT EXISTS videomaker (
       userid integer,
       name text,
       info text,
       url text,
       call text
    )""")
  db.commit()
  cur.close()
  db.close()

  mstart = types.InlineKeyboardMarkup(row_width=1)
  send = types.InlineKeyboardButton('НАЧАТЬ', callback_data='start')
  mstart.add(send)
  bot.edit_message_text(chat_id=message.chat.id, message_id=message_to_edit.message_id, text= 'Всё супер, можно продолжить!', reply_markup=mstart)


@bot.callback_query_handler(func=lambda call:True)
def callback(call):
 #Панельки
#Меню
  markupstart0 = types.InlineKeyboardMarkup(row_width=1)
  send = types.InlineKeyboardButton('Оставить заявку', callback_data='send0')
  my = types.InlineKeyboardButton('Моя заявка', callback_data='my0')
  markupstart0.add(send, my)

  markupstart1 = types.InlineKeyboardMarkup(row_width=1)
  send = types.InlineKeyboardButton('Изменить или оставить новую заявку', callback_data='send0')
  my = types.InlineKeyboardButton('Моя заявка', callback_data='my0')
  markupstart1.add(send, my)

  userid = call.from_user.id
  db = sqlite3.connect('users.db')
  cur = db.cursor()
  for x in cur.execute(f"SELECT artist FROM user WHERE userid = '{userid}'"):
    one = x[0]
  for y in cur.execute(f"SELECT bitmaker FROM user WHERE userid = '{userid}'"):
    two = y[0]
  for a in cur.execute(f"SELECT painter FROM user WHERE userid = '{userid}'"):
    three = a[0]
  for c in cur.execute(f"SELECT videomaker FROM user WHERE userid = '{userid}'"):
    four = c[0]
  db.commit()
  cur.close()
  db.close()

  sumx = int
  sumx = one + two + three + four
  if one == 1:
    oneg = '✅'
  else:
    oneg = '❌'
  if two == 1:
    twog = '✅'
  else:
    twog = '❌'
  if three == 1:
    threeg = '✅'
  else:
    threeg = '❌'
  if four == 1:
    fourg = '✅'
  else:
    fourg = '❌'

  if sumx >= 1:
    markupstart = markupstart1
  else:
    markupstart = markupstart0
#Панель заявки
  requ = types.InlineKeyboardMarkup(row_width=1)  
  back = types.InlineKeyboardButton('Назад 🔻', callback_data='back')
  requ.add(back)  

#Панель формирования
  markup0 = types.InlineKeyboardMarkup(row_width=1)
  artist = types.InlineKeyboardButton('Исполнитель 🎙', callback_data='artist0')
  bitmaker = types.InlineKeyboardButton('Битмейкер 💣 / Аранжировщик 🎶', callback_data='bitmaker0')
  painter = types.InlineKeyboardButton('Художник 🖌', callback_data='painter0')
  videomaker = types.InlineKeyboardButton('Клипмейкер 📽 / Видеомонтажер 🎞', callback_data='videomaker0')
  back = types.InlineKeyboardButton('Назад 🔻', callback_data='back')
  markup0.add(artist, bitmaker, painter, videomaker, back)

  if call.message:
    if call.data == "my0":
      bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.id, text= '💠Информация о ваших заявках:\n<b>Ваш ID: ' + str(userid) + '\n🎙Исполнитель: ' + str(oneg) + ' \n💣Битмейкер: ' + str(twog) + ' \n🎶Аранжировщик: ' + str(twog) + ' \n🖌Художник: ' + str(threeg) + ' \n📽Клипмейкер: ' + str(fourg) + ' \n🎞Видеомонтажер: ' + str(fourg) + ' </b>', parse_mode='html', reply_markup=requ)


    if call.data == 'start':
      bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.id, text= 'Привет! Здесь ты можешь оставить свою заявку.', reply_markup=markupstart)
    if call.data == 'send0':
      message_to_delete = bot.send_message(call.message.chat.id, '🌦')
      time.sleep(2)
      bot.delete_message(call.message.chat.id, message_id=message_to_delete.message_id)
      bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.id, text= 'Пожалуйста, выбери вид деятельности:', reply_markup=markup0)
    if call.data == 'back':
      bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.id, text= 'Привет! Здесь ты можешь оставить свою заявку.', reply_markup=markupstart)
    
    #Выбор деятельности
    elif call.data == 'artist0':
      sent = bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.id, text= 'Вы хотите оставить заявку как Исполнитель 🎙. \n\nПожалуйста, напишите ваше имя:')
      bot.register_next_step_handler(sent, giveartist)

    if call.data == 'bitmaker0':
      sent = bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.id, text= 'Вы хотите оставить заявку как Битмейкер 💣 / Аранжировщик 🎶. \n\nПожалуйста, напишите ваше имя:')
      bot.register_next_step_handler(sent, givebitmaker)

    if call.data == 'painter0':
      sent = bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.id, text= 'Вы хотите оставить заявку как Художник 🖌. \n\nПожалуйста, напишите ваше имя:')
      bot.register_next_step_handler(sent, givepainter)

    if call.data == 'videomaker0':
      sent = bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.id, text= 'Вы хотите оставить заявку как Клипмейкер 📽 / Видеомонтажер 🎞. \n\nПожалуйста, напишите ваше имя:')
      bot.register_next_step_handler(sent, givevideomaker)








#Заполнение для Исполнитель
def giveartist(message):
  ispname = message.text
  userid = message.from_user.id
  db = sqlite3.connect('artists.db')
  cur = db.cursor()
  cur.execute(f'SELECT userid FROM artist WHERE userid = "{userid}"')
  if cur.fetchone() is None:
    cur.execute(f"INSERT INTO artist VALUES (?, ?, ?, ?, ?)", (userid, 0, 0, 0, 0))
  cur.execute(f'UPDATE artist SET name == ? WHERE userid == "{userid}"', (ispname,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.info_ispol), parse_mode='html')
  bot.register_next_step_handler(sent, giveartist2)

def giveartist2(message):
  info = message.text
  userid = message.from_user.id
  db = sqlite3.connect('artists.db')
  cur = db.cursor()
  cur.execute(f'UPDATE artist SET info == ? WHERE userid == "{userid}"', (info,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.url), parse_mode='html')
  bot.register_next_step_handler(sent, giveartist3)

def giveartist3(message):
  url = message.text
  userid = message.from_user.id
  db = sqlite3.connect('artists.db')
  cur = db.cursor()
  cur.execute(f'UPDATE artist SET url == ? WHERE userid == "{userid}"', (url,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.call), parse_mode='html')
  bot.register_next_step_handler(sent, giveartist4)

def giveartist4(message):
  call = message.text
  userid = message.from_user.id
  db = sqlite3.connect('artists.db')
  cur = db.cursor()
  cur.execute(f'UPDATE artist SET call == ? WHERE userid == "{userid}"', (call,))
  db.commit()
  cur.close()
  db.close()
  db = sqlite3.connect('users.db')
  cur = db.cursor()
  cur.execute(f'UPDATE user SET artist == ? WHERE userid == "{userid}"', (1,))
  db.commit()
  cur.close()
  db.close()

  markupstart = types.InlineKeyboardMarkup(row_width=1)
  send = types.InlineKeyboardButton('Изменить или оставить новую заявку', callback_data='send0')
  my = types.InlineKeyboardButton('Моя заявка', callback_data='my0')
  markupstart.add(send, my)
  message_to_edit = bot.send_message(message.chat.id, '⛈️')
  time.sleep(3)
  bot.edit_message_text(chat_id=message.chat.id, message_id=message_to_edit.message_id, text=str(mirconfig.final), parse_mode='html', reply_markup=markupstart)



#Заполнение для Битмейкера
def givebitmaker(message):
  bitname = message.text
  userid = message.from_user.id
  db = sqlite3.connect('bitmakers.db')
  cur = db.cursor()
  cur.execute(f'SELECT userid FROM bit WHERE userid = "{userid}"')
  if cur.fetchone() is None:
    cur.execute(f"INSERT INTO bit VALUES (?, ?, ?, ?, ?)", (userid, 0, 0, 0, 0))
  cur.execute(f'UPDATE bit SET name == ? WHERE userid == "{userid}"', (bitname,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.info_bitmaker), parse_mode='html')
  bot.register_next_step_handler(sent, givebitmaker2)

def givebitmaker2(message):
  info = message.text
  userid = message.from_user.id
  db = sqlite3.connect('bitmakers.db')
  cur = db.cursor()
  cur.execute(f'UPDATE bit SET info == ? WHERE userid == "{userid}"', (info,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.url), parse_mode='html')
  bot.register_next_step_handler(sent, givebitmaker3)

def givebitmaker3(message):
  url = message.text
  userid = message.from_user.id
  db = sqlite3.connect('bitmakers.db')
  cur = db.cursor()
  cur.execute(f'UPDATE bit SET url == ? WHERE userid == "{userid}"', (url,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.call), parse_mode='html')
  bot.register_next_step_handler(sent, givebitmaker4)

def givebitmaker4(message):
  call = message.text
  userid = message.from_user.id
  db = sqlite3.connect('bitmakers.db')
  cur = db.cursor()
  cur.execute(f'UPDATE bit SET call == ? WHERE userid == "{userid}"', (call,))
  db.commit()
  cur.close()
  db.close()
  db = sqlite3.connect('users.db')
  cur = db.cursor()
  cur.execute(f'UPDATE user SET bitmaker == ? WHERE userid == "{userid}"', (1,))
  db.commit()
  cur.close()
  db.close()

  markupstart = types.InlineKeyboardMarkup(row_width=1)
  send = types.InlineKeyboardButton('Изменить или оставить новую заявку', callback_data='send0')
  my = types.InlineKeyboardButton('Моя заявка', callback_data='my0')
  markupstart.add(send, my)
  message_to_edit = bot.send_message(message.chat.id, '⛈️')
  time.sleep(3)
  bot.edit_message_text(chat_id=message.chat.id, message_id=message_to_edit.message_id, text=str(mirconfig.final), parse_mode='html', reply_markup=markupstart)

#Заполнение для Художника
def givepainter(message):
  bitname = message.text
  userid = message.from_user.id
  db = sqlite3.connect('painters.db')
  cur = db.cursor()
  cur.execute(f'SELECT userid FROM paint WHERE userid = "{userid}"')
  if cur.fetchone() is None:
    cur.execute(f"INSERT INTO paint VALUES (?, ?, ?, ?, ?)", (userid, 0, 0, 0, 0))
  cur.execute(f'UPDATE paint SET name == ? WHERE userid == "{userid}"', (bitname,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.info_painter), parse_mode='html')
  bot.register_next_step_handler(sent, givepainter2)

def givepainter2(message):
  info = message.text
  userid = message.from_user.id
  db = sqlite3.connect('painters.db')
  cur = db.cursor()
  cur.execute(f'UPDATE paint SET info == ? WHERE userid == "{userid}"', (info,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.url_painter), parse_mode='html')
  bot.register_next_step_handler(sent, givepainter3)

def givepainter3(message):
  url = message.text
  userid = message.from_user.id
  db = sqlite3.connect('painters.db')
  cur = db.cursor()
  cur.execute(f'UPDATE paint SET url == ? WHERE userid == "{userid}"', (url,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.call), parse_mode='html')
  bot.register_next_step_handler(sent, givepainter4)

def givepainter4(message):
  call = message.text
  userid = message.from_user.id
  db = sqlite3.connect('painters.db')
  cur = db.cursor()
  cur.execute(f'UPDATE paint SET call == ? WHERE userid == "{userid}"', (call,))
  db.commit()
  cur.close()
  db.close()
  db = sqlite3.connect('users.db')
  cur = db.cursor()
  cur.execute(f'UPDATE user SET painter == ? WHERE userid == "{userid}"', (1,))
  db.commit()
  cur.close()
  db.close()

  markupstart = types.InlineKeyboardMarkup(row_width=1)
  send = types.InlineKeyboardButton('Изменить или оставить новую заявку', callback_data='send0')
  my = types.InlineKeyboardButton('Моя заявка', callback_data='my0')
  markupstart.add(send, my)
  message_to_edit = bot.send_message(message.chat.id, '⛈️')
  time.sleep(3)
  bot.edit_message_text(chat_id=message.chat.id, message_id=message_to_edit.message_id, text=str(mirconfig.final), parse_mode='html', reply_markup=markupstart)

#Заполнение для Клипмейкера
def givevideomaker(message):
  bitname = message.text
  userid = message.from_user.id
  db = sqlite3.connect('videomakers.db')
  cur = db.cursor()
  cur.execute(f'SELECT userid FROM videomaker WHERE userid = "{userid}"')
  if cur.fetchone() is None:
    cur.execute(f"INSERT INTO videomaker VALUES (?, ?, ?, ?, ?)", (userid, 0, 0, 0, 0))
  cur.execute(f'UPDATE videomaker SET name == ? WHERE userid == "{userid}"', (bitname,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.info_clip), parse_mode='html')
  bot.register_next_step_handler(sent, givevideomaker2)

def givevideomaker2(message):
  info = message.text
  userid = message.from_user.id
  db = sqlite3.connect('videomakers.db')
  cur = db.cursor()
  cur.execute(f'UPDATE videomaker SET info == ? WHERE userid == "{userid}"', (info,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.url_clip), parse_mode='html')
  bot.register_next_step_handler(sent, givevideomaker3)

def givevideomaker3(message):
  url = message.text
  userid = message.from_user.id
  db = sqlite3.connect('videomakers.db')
  cur = db.cursor()
  cur.execute(f'UPDATE videomaker SET url == ? WHERE userid == "{userid}"', (url,))
  db.commit()
  cur.close()
  db.close()
  sent = bot.send_message(message.chat.id, text=str(mirconfig.call), parse_mode='html')
  bot.register_next_step_handler(sent, givevideomaker4)

def givevideomaker4(message):
  call = message.text
  userid = message.from_user.id
  db = sqlite3.connect('videomakers.db')
  cur = db.cursor()
  cur.execute(f'UPDATE videomaker SET call == ? WHERE userid == "{userid}"', (call,))
  db.commit()
  cur.close()
  db.close()
  db = sqlite3.connect('users.db')
  cur = db.cursor()
  cur.execute(f'UPDATE user SET videomaker == ? WHERE userid == "{userid}"', (1,))
  db.commit()
  cur.close()
  db.close()

  markupstart = types.InlineKeyboardMarkup(row_width=1)
  send = types.InlineKeyboardButton('Изменить или оставить новую заявку', callback_data='send0')
  my = types.InlineKeyboardButton('Моя заявка', callback_data='my0')
  markupstart.add(send, my)
  message_to_edit = bot.send_message(message.chat.id, '⛈️')
  time.sleep(3)
  bot.edit_message_text(chat_id=message.chat.id, message_id=message_to_edit.message_id, text=str(mirconfig.final), parse_mode='html', reply_markup=markupstart)   

@bot.message_handler(content_types = ['text'])
def file(message):
  if message.text.lower() == "|file":
    userid = message.from_user.id
    if userid == 5121798413:
      doc = open('artists.db', 'rb')
      bot.send_document(message.from_user.id, doc)

      doc = open('bitmakers.db', 'rb')
      bot.send_document(message.from_user.id, doc)

      doc = open('painters.db', 'rb')
      bot.send_document(message.from_user.id, doc)

      doc = open('videomakers.db', 'rb')
      bot.send_document(message.from_user.id, doc)

      bot.send_message(message.chat.id, '<a href="https://inloop.github.io/sqlite-viewer/#">ПРОВЕРКА ДОКУМЕНТА</a>', parse_mode='html')
      bot.send_message(message.chat.id, '<a href="https://sqliteviewer.app/">ПРОВЕРКА ДОКУМЕНТА</a>', parse_mode='html')
    else:
      message_to_delete = bot.send_message(message.chat.id, '😿', parse_mode='html')
      time.sleep(3)
      bot.delete_message(message.chat.id, message_id=message_to_delete.message_id)
bot.polling(none_stop=True, interval=0)
