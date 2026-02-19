from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, inline_keyboard_markup, inline_keyboard_button
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder



def menu_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text='Почему я люблю тебя?', callback_data='love')
    kb.button(text='Случайное фото', callback_data='photo')
    kb.button(text='Почтовый ящик',callback_data='mailbox')
    kb.button(text='Случайный факт', callback_data='voice')
    kb.button(text='Помощь с ботом', callback_data='help')
    kb.adjust(3)
    return kb.as_markup()

#################################################################################

def photo_kb():
    kbb = InlineKeyboardBuilder()
    kbb.button(text='Вернуться к меню', callback_data='returntomenu')
    kbb.button(text='Случайное фото', callback_data='photo')
    kbb.adjust(3)
    return kbb.as_markup()




def mailbox_kb():
    mkb = InlineKeyboardBuilder()
    mkb.button(text='Прочитать',callback_data='Yes')
    mkb.button(text='Вернуться к меню', callback_data='ReturnMenu')
    mkb.adjust(2)
    return mkb.as_markup()




