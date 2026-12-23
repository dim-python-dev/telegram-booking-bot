from aiogram import Bot

async def send_notification_to_admin(bot: Bot, admin_id: int, booking_data: dict):
    notification = (f"New booking request:\n\n"
              f"Service: {booking_data['service']}\n"
              f"Customer: {booking_data['customer_name']}\n"
              f"Phone: {booking_data['phone']}\n"
              f"Status: {booking_data['status']}"
    )

    await bot.send_message(
        chat_id=admin_id,
        text=notification,
        parse_mode=None)