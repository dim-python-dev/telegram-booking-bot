from aiogram.fsm.state import State, StatesGroup

class Booking(StatesGroup):
    waiting_for_name = State()
    waiting_for_phone = State()
    waiting_for_continue = State()