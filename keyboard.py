from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, inline_keyboard_markup, inline_keyboard_button
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder


#default menu. Inside this kb we have all necessary functions
def menu_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text='Why do i love you?', callback_data='love')
    kb.button(text='Random photo', callback_data='photo')
    kb.button(text='Mailbox',callback_data='mailbox')
    kb.button(text='Random fact', callback_data='voice')
    kb.button(text='Help with bot', callback_data='help')
    kb.adjust(3)
    return kb.as_markup()

#this is keyboard connected with function 'random photo'. it appears after that function

def photo_kb():
    kbb = InlineKeyboardBuilder()
    kbb.button(text='Return to menu', callback_data='returntomenu')
    kbb.button(text='random photo', callback_data='photo')
    kbb.adjust(3)
    return kbb.as_markup()



#this is mailbox. One button can read the mail, another - return to menu
def mailbox_kb():
    mkb = InlineKeyboardBuilder()
    mkb.button(text='Open',callback_data='Yes')
    mkb.button(text='Return to menu', callback_data='ReturnMenu')
    mkb.adjust(2)
    return mkb.as_markup()





