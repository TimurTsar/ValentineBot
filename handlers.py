import os
import random
from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, FSInputFile
from pathlib import Path


import keyboard as kb
router = Router()

wdilu = [
        'Your smile is the best thing i have seen in my life 🫶', 
        'Your eyes is the best which looked at me ❤️', 
        'You are cute, but a little bit crazy 💋😝', 
        'Your support is the most important thing i have ☺️', 
        'for no reason, i do not need reasons to love you 🫶',
        'you are sweety 😋',
        "your hugs are the warmest 🫂"
    ]


########################################################


#простенькая команда /хелп
@router.message(Command('help'))
async def get_help(message: Message):
    await message.answer('')

@router.callback_query(F.data == 'voice')
async def random_fact(call: CallbackQuery):
    facts=[
        "суммарно наши отношения длятся больше года",
        "ты первая девушка, которой я начал делать такие дорогие подарки. И кстати, я не жалею что дарил тебе их, будет возможность - будут тысячи таких моментов",
        "наше мемное слово в прошлых отношениях - шишпидишпдр, в этих - млеплю",
        "если ты молчишь - я начинаю думать, что ты обижаешься. Это страшно...",
        "я ОООЧЕНЬ люблю водить нас куда-то. Я обожаю ходить с тобой в Мак или покупать вкусняшки и кушать вместе!",
        "на 2-3 месяце отношений, мы уже продумали совместную жизнь в Киеве. Дай бог чтоб мы смогли!!!"

    ]
    await call.message.edit_text('Интересный факт о наших отношениях: '+random.choice(facts),reply_markup=kb.menu_kb())
    await call.answer()




#кнопка "почему я тебя люблю"
@router.callback_query(F.data == 'love')
async def love(callback: CallbackQuery):
    
    await callback.message.edit_text('Я тебя люблю, потому что '+random.choice(wdilu), reply_markup=kb.menu_kb())
    await callback.answer()



#кнопка "случайное фото"
@router.callback_query(F.data == "photo")
async def send_random_photo(call: CallbackQuery):
    PHOTOS_DIR = "photos"

    photos = [
        f for f in os.listdir(PHOTOS_DIR)
        if f.endswith((".jpg", ".png"))
    ]

    if not photos:
        await call.message.answer("Фоток пока нет 😢")
        await call.answer()
        return

    random_photo = random.choice(photos)
    photo_path = os.path.join(PHOTOS_DIR, random_photo)

    await call.message.answer_photo(
        photo=FSInputFile(photo_path),
        caption="📸 Наш момент 💘", reply_markup=kb.photo_kb()
    )
    await call.answer()


#Help with bot
@router.callback_query(F.data == 'help')
async def give_help(call: CallbackQuery):
    await call.message.edit_text(
        'Я - валентинка Маргориты! Только Марго может посмотреть мое содержимое, поскольку на валентинке стоит пароль. \nФункция "Почему я тебя люблю?"  рассказывает о всех причинах, почему я тебя люблю; функция "фото" показывает случайное фото (бот сам решает, что показать); Функция "Факты об отношениях" показывает случайный факт о нас с тобой; функция "Почтовый ящик" включает в себя твой почтовый ящик, где я буду тебе присылать сообщения. Хорошего дня!' ,reply_markup=kb.menu_kb())
    await call.answer()

########################################

@router.callback_query(F.data == 'returntomenu')
async def returntomenu(call: CallbackQuery):
    await call.message.answer('Возвращаю в меню',reply_markup=kb.menu_kb())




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
