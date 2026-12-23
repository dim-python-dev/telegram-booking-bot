import logging

from datetime import datetime

from aiogram import Bot, F, Router
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    CallbackQuery,
    Message,
    ReplyKeyboardRemove
)

from constants import (
    ENTER_NAME_MESSAGE, 
    ENTER_PHONE_MESSAGE, 
    PHONE_ERROR_MESSAGE,
    BOOKING_SUCCESS_MESSAGE, 
    WOULD_YOU_LIKE_TO_BOOK_AGAIN_MESSAGE,
    USERID_NOT_FOUND_MESSAGE, 
    ENTER_NAME_AS_TEXT_MESSAGE
)

from states import Booking
from keyboards import SERVICES, continue_inline_keyboard

from services.validation import validate_phone
from services.booking_storage import save_booking
from services.notifications import send_notification_to_admin

logger = logging.getLogger(__name__)

router = Router()

@router.message(Booking.waiting_for_name)
async def process_name(
    message: Message,
    state: FSMContext
):
    name = message.text

    if not name or not name.strip():
        await message.answer(
            ENTER_NAME_AS_TEXT_MESSAGE
        )
        return

    await state.update_data(
        name=name.strip()
        )

    await state.set_state(
        Booking.waiting_for_phone
    )

    await message.answer(
        ENTER_PHONE_MESSAGE
    )

@router.message(Booking.waiting_for_phone)
async def process_phone(
    message: Message,
    state: FSMContext,
    bot: Bot,
    admin_id: int
):
    phone = message.text

    if phone is None:
        await message.answer(
            ENTER_PHONE_MESSAGE
        )
        return

    if not validate_phone(phone):

        await message.answer(
            PHONE_ERROR_MESSAGE
        )
        return

    await state.update_data(
        phone=phone
    )


    data = await state.get_data()
    
    user = message.from_user
    if user is None:
        await message.answer(
            USERID_NOT_FOUND_MESSAGE
        )
        return

    booking_data = {
        "user_id": user.id,
        "username": user.username,
        "service": data['service'],
        "customer_name": data['name'],
        "phone": data['phone'],
        "status": 'new',
        "created_at": datetime.now().isoformat()
        }
        
    try: 
        save_booking(booking_data)

        logger.info("Booking saved successfully.")

    except (OSError, ValueError):

        logger.exception("Failed to save booking.")
        await message.answer(
            "Sorry! We couldn't save your booking. \n"
            "Please send your phone number later or use /cancel."
        )
        return
    
    try:
        await send_notification_to_admin(bot=bot, 
            admin_id=admin_id,
            booking_data=booking_data)
        logger.info("Admin notification sent successfully.")
    except Exception:
        logger.exception("Failed to send admin notification.")

    await message.answer(
        f"{BOOKING_SUCCESS_MESSAGE}"
        f"\n\nService: {data['service']}\n"
        f"Name: {data['name']}\n"
        f"Phone: {data['phone']}"
    )


    await state.set_state(
        Booking.waiting_for_continue
    )

    await message.answer(
        WOULD_YOU_LIKE_TO_BOOK_AGAIN_MESSAGE,
        reply_markup=continue_inline_keyboard
    )

@router.callback_query(StateFilter(None), F.data.startswith("service:"))
async def service_selection_inline(
    callback: CallbackQuery,
    state: FSMContext
):
    if callback.data is None:
        await callback.answer(
            "Invalid selection."
        )
        return

    service = callback.data.removeprefix("service:")

    if service not in SERVICES:
        await callback.answer(
            "Invalid selection.",
            show_alert=True
        )
        return

    await callback.answer()

    if not isinstance(callback.message, Message):
        return

    await state.update_data(service=service)

    await state.set_state(
        Booking.waiting_for_name
    )

    await callback.message.edit_reply_markup(reply_markup=None)

    await callback.message.answer(
        f"{service} selected. Price: {SERVICES[service]} EUR.\n\n"
        f"{ENTER_NAME_MESSAGE}",
        reply_markup=ReplyKeyboardRemove()
    )