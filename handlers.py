import os
import random
from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, FSInputFile
from pathlib import Path


import keyboard as kb
router = Router()


#this list is important for our function "Why do i love you?"
wdilu = [
        'Your smile is the best thing i have seen in my life 🫶', 
        'Your eyes is the best which looked at me ❤️', 
        'You are cute, but a little bit crazy 💋😝', 
        'Your support is the most important thing i have ☺️', 
        'for no reason, i do not need reasons to love you 🫶',
        'you are sweety 😋',
        "your hugs are the warmest 🫂"
    ]


#so, this function takes random fact from list and send it to user
@router.callback_query(F.data == 'voice')
async def random_fact(call: CallbackQuery):
    facts=[
        "We are together for one year",
        "You are the first girl who i make such expensive gifts to. If i have an opportunity - i will do it again! ",
        "if you are silent - i start thinking that you are furious at me",
        "I do like going somewhere with you. I love visiting cafes and reastaurants",
        "since 2 months of relationships we started to plan our life in capital city :)"

    ]
    await call.message.edit_text('Interesting fact about our relationships: '+random.choice(facts),reply_markup=kb.menu_kb())
    await call.answer()




#the same construction. we have list "wdilu" and it takes random reason and send it to user
@router.callback_query(F.data == 'love')
async def love(callback: CallbackQuery):
    
    await callback.message.edit_text('I love you, because '+random.choice(wdilu), reply_markup=kb.menu_kb())
    await callback.answer()



#the same, but instead of phrases it sends random photo from folder with photos
@router.callback_query(F.data == "photo")
async def send_random_photo(call: CallbackQuery):
    PHOTOS_DIR = "photos"

    photos = [
        f for f in os.listdir(PHOTOS_DIR)
        if f.endswith((".jpg", ".png"))
    ]

    if not photos:
        await call.message.answer("Out of order. Try again later 😢")
        await call.answer()
        return

    random_photo = random.choice(photos)
    photo_path = os.path.join(PHOTOS_DIR, random_photo)

    await call.message.answer_photo(
        photo=FSInputFile(photo_path),
        caption="📸 Our moment 💘", reply_markup=kb.photo_kb()
    )
    await call.answer()


#Help with bot
@router.callback_query(F.data == 'help')
async def give_help(call: CallbackQuery):
    await call.message.edit_text(
        'This button explains all functions in this bot' ,reply_markup=kb.menu_kb())
    await call.answer()

########################################


#this button is in function ''
@router.callback_query(F.data == 'returntomenu')
async def returntomenu(call: CallbackQuery):
    await call.message.answer('Returning to menu...',reply_markup=kb.menu_kb())




#########################################
#Почтовый ящик:

@router.callback_query(F.data == 'mailbox')
async def yes(call: CallbackQuery):
    await call.message.answer('На твоем почтовом ящике есть сообщение! Хочешь прочесть?',reply_markup=kb.mailbox_kb())
    await call.answer()

@router.callback_query(F.data == 'Yes')
async def yess(call: CallbackQuery):
    await call.message.answer('Дата: 14.02.2026\nот кого: Тимур\nКому: Маргорите\n\nДорогая Маргоша! Я поздравляю тебя с днем влюбленніх, с 14 февраля. Не буду говорить много, хочу лишь сказать что ты самая красивая, самая лучшая и самая любимая девушка на свете! Я тебя очень сильно люблю, я уверен что мы с тобой доживем до нашей свадьбы. В прошлых отношениях не получилось, но в этих точно получится!!! Люблю тебя максимально ❤️❤️❤️💋💋💋\n\nТимур.')

@router.callback_query(F.data == 'ReturnMenu')
async def returning(call: CallbackQuery):
    await call.message.answer('Возвращаю в меню...',reply_markup=kb.menu_kb())

    await call.answer()


