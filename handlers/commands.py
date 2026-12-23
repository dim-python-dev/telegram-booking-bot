from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext

from constants import (
    START_MESSAGE,
    HELP_MESSAGE,
    ABOUT_MESSAGE,
    BOOKING_CANCELLED_MESSAGE,
    NO_ACTIVE_BOOKING_MESSAGE,
    CHOOSE_SERVICE_MESSAGE,
    BOOKING_ALREADY_SAVED_MESSAGE
)

from keyboards import services_inline_keyboard
from states import Booking

router = Router()

@router.message(CommandStart())
async def cmd_start(
    message: Message,
    state: FSMContext
):
    await state.clear()

    await message.answer(
        START_MESSAGE,
        reply_markup=services_inline_keyboard
    )

@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        HELP_MESSAGE
    )


@router.message(Command("about"))
async def cmd_about(message: Message):
    await message.answer(
        ABOUT_MESSAGE
    )


@router.message(Command("cancel"))
async def cmd_cancel(
    message: Message,
    state: FSMContext
):
    current_state = await state.get_state()

    if current_state is None:
        await message.answer(
            NO_ACTIVE_BOOKING_MESSAGE
        )
        return

    if current_state == Booking.waiting_for_continue.state:
        await state.clear()
        await message.answer(
                            BOOKING_ALREADY_SAVED_MESSAGE,
                            reply_markup=ReplyKeyboardRemove()
                            )
        return

    await state.clear()

    await message.answer(
        BOOKING_CANCELLED_MESSAGE,
        reply_markup=ReplyKeyboardRemove()
    )

    await message.answer(
        CHOOSE_SERVICE_MESSAGE,
        reply_markup=services_inline_keyboard
    )