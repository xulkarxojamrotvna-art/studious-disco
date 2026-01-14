from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu=ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="🏫  Darslik haqida" )],
        [KeyboardButton(text="📚  matematika"), KeyboardButton(text="👨🏻‍🏫  Tarix"),],
        [KeyboardButton(text="📱 musiqani nomeri",request_contact=True), KeyboardButton(text="🎈  fiskultura"),]

] ,resize_keyboard=True)


Kurslar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Kopaytirish"),KeyboardButton(text="Qoshish")],
    [KeyboardButton(text="Ayirish"),KeyboardButton(text="Bolish")],
    [KeyboardButton(text="🔙orqaga")]
],resize_keyboard=True)

admin_kb=ReplyKeyboardMarkup(keyboard=[
       [KeyboardButton(text="Hammaga sms yuborish")],
       [KeyboardButton(text="Hammaga video yuborish")],
       [KeyboardButton(text="Hammaga rasim jonatish")] ,
      [KeyboardButton(text="Hammaga musiqa  jonatish")],
],resize_keyboard=True)












