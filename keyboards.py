from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

from constants import YES_BUTTON, NO_BUTTON

SERVICES = {
    "Haircut": 20,
    "Manicure": 30,
    "Consultation": 50
}

services_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text=service)] 
        for service in SERVICES
        ],
    resize_keyboard=True
)

continue_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text=YES_BUTTON)],
        [KeyboardButton(text=NO_BUTTON)]
    ],
    resize_keyboard=True
)

services_inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text=service, callback_data=f"service:{service}")] 
        for service in SERVICES
    ]
)

continue_inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text=YES_BUTTON, callback_data="booking:yes"),
        InlineKeyboardButton(text=NO_BUTTON, callback_data="booking:no")]
    ]
)