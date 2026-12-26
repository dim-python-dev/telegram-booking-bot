# Telegram Booking Bot

A Telegram bot for collecting and managing customer booking requests.

Built with Python and aiogram 3.

## 📌 About the Project

Telegram Booking Bot is a simple booking request management
system designed for small businesses.

The bot allows customers to select a service, provide their
contact information, and submit a booking request directly
through Telegram.

All booking requests are saved locally in JSON format,
and the administrator receives a Telegram notification
whenever a new booking is created.

This project was developed as part of my Python backend
development learning journey.

## ✨ Features

- Service selection using inline keyboards
- Display of service prices
- Customer name collection
- Phone number validation
- Booking request storage in JSON
- Telegram notifications for the administrator
- Finite State Machine (FSM) for conversation management
- Booking cancellation
- Ability to submit multiple booking requests
- Error handling and logging

## 🛠 Technologies

- Python
- aiogram 3
- Python asyncio
- Finite State Machine (FSM)
- JSON
- python-dotenv
- Logging

## Documentation

- docs/PROJECT_OVERVIEW.md
- docs/ARCHITECTURE.md
- docs/BOOKING_WORKFLOW.md
- docs/TECHNICAL_DECISIONS.md
- docs/KNOWN_LIMITATIONS.md
- docs/DEVELOPMENT_ROADMAP.md

## 📂 Project Structure

```text
booking_bot/
│
├── main.py
├── constants.py
├── keyboards.py
├── states.py
│
├── handlers/
│   ├── commands.py
│   ├── booking.py
│   └── continue_booking.py
│
├── services/
│   ├── booking_storage.py
│   ├── notifications.py
│   └── validation.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/dim-python-dev/telegram-booking-bot
cd telegram-booking-bot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

You can copy the example configuration:

```powershell
Copy-Item .env.example .env
```

Add your credentials:

```env
BOT_TOKEN=your_telegram_bot_token
ADMIN_ID=your_telegram_admin_id
```

- `BOT_TOKEN`: Telegram bot token obtained from BotFather.
- `ADMIN_ID`: Telegram user ID of the administrator who receives notifications.

Never publish your real bot token.

### 5. Run the bot

```bash
python main.py
```

The bot will start receiving Telegram updates.

## 🤖 Available Commands

| Command | Description |
|---------|-------------|
| `/start` | Start a new booking request |
| `/help` | Display help information |
| `/about` | Show information about the bot |
| `/cancel` | Cancel the current booking conversation |
| `/myid` | Display the current Telegram chat ID |

## 📋 Booking Workflow

1. The customer starts the bot using `/start`.
2. The bot displays available services.
3. The customer selects a service.
4. The bot displays the service price.
5. The customer enters their name.
6. The customer provides a phone number.
7. The phone number is validated.
8. The booking request is saved in JSON format.
9. The administrator receives a Telegram notification.
10. The customer can submit another request or finish the conversation.

## 💾 Booking Data

Booking requests are stored locally in a JSON file.

Each booking contains:

- Telegram user ID
- Telegram username
- Selected service
- Customer name
- Phone number
- Booking status
- Creation timestamp

Customer information should be handled securely.

The JSON storage file and application logs should not be
committed to a public repository.

## 📸 Screenshots

### 1. Service Selection

![Service selection](screenshots/01-start.png)

### 2. Booking Process

![Booking process](screenshots/02-booking.png)

### 3. Booking Confirmation

![Booking confirmation](screenshots/03-success.png)

### 4. Administrator Notification

![Administrator notification](screenshots/04-admin-notification.png)

## ⚠️ Current Limitations

Version 1.0 focuses on collecting booking requests.

It does not currently support:

- Calendar integration
- Appointment date and time selection
- Automatic availability checking
- Booking management by administrators
- Online payments
- Database storage

Booking requests are stored in JSON rather than a database.

## 🚀 Planned Improvements

Future development is planned for Telegram Booking Bot 2.0.

Potential improvements include:

- SQLite database integration
- Appointment date and time selection
- Booking management
- Availability checking
- Improved administrator functionality

## 👨‍💻 Project Purpose

This project demonstrates practical experience with:

- Asynchronous Python programming
- Telegram Bot API integration using aiogram
- FSM-based conversation workflows
- Input validation
- Modular application architecture
- Data persistence
- Error handling and logging

The project is intended for educational and portfolio purposes.