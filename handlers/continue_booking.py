from aiogram import Router, F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    CallbackQuery,
    Message
)

from constants import CHOOSE_SERVICE_MESSAGE, THANK_YOU_MESSAGE, YES_OR_NO_MESSAGE

from states import Booking
from keyboards import services_inline_keyboard, continue_inline_keyboard

router = Router()

@router.callback_query(
        StateFilter(Booking.waiting_for_continue), 
        F.data.in_({"booking:yes", "booking:no"})
)
async def process_continue_inline(
    callback: CallbackQuery,
    state: FSMContext
):
    await callback.answer()

    if not isinstance(callback.message, Message):
        return

    await callback.message.edit_reply_markup(reply_markup=None)

    if callback.data == "booking:yes":

        await state.clear()

        await callback.message.answer(
            CHOOSE_SERVICE_MESSAGE,
            reply_markup=services_inline_keyboard
        )

    elif callback.data == "booking:no":

        await state.clear()

        await callback.message.answer(
            THANK_YOU_MESSAGE
        )

# Handle unexpected text while waiting for Yes/No
@router.message(Booking.waiting_for_continue)
async def process_continue_text(
    message: Message,
):
    await message.answer(
        YES_OR_NO_MESSAGE,
        reply_markup=continue_inline_keyboard
    )