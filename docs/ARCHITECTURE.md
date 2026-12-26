# Telegram Booking Bot 1.0
## Software Architecture

### 1. Overview

Telegram Booking Bot is an asynchronous Python application
built with aiogram 3.

The application collects customer booking requests through
Telegram, validates user input, stores booking information
in a local JSON file, and sends notifications to an administrator.

The project follows a modular architecture that separates
Telegram event handling from supporting services.

The main architectural goals are:

- Separation of responsibilities
- Readable and maintainable code
- Reusable service functions
- Structured conversation management
- Centralized configuration
- Error handling and logging

The application is designed as a small, single-process
Telegram bot using long polling.

---

### 2. Project Structure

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
├── docs/
│   ├── PROJECT_OVERVIEW.md
│   └── ARCHITECTURE.md
│
├── screenshots/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

Runtime files such as `.env`, `bookings.json`, and `bot.log`
are excluded from version control.

---

### 3. Application Entry Point

**Module:** `main.py`

The main module is responsible for initializing and
starting the Telegram bot.

Its responsibilities include:

1. Loading environment variables.
2. Validating required configuration.
3. Configuring application logging.
4. Creating the aiogram Bot instance.
5. Creating the Dispatcher instance.
6. Registering application routers.
7. Starting Telegram long polling.

The application registers three routers:

```python
dp.include_router(commands_router)
dp.include_router(booking_router)
dp.include_router(continue_router)
```

The administrator ID is passed to the dispatcher
through the polling context:

```python
await dp.start_polling(
    bot,
    admin_id=ADMIN_ID
)
```

This allows handlers to receive `admin_id`
through aiogram dependency injection.

The application uses environment variables
for sensitive configuration.

Required variables:

- `BOT_TOKEN`
- `ADMIN_ID`

---

### 4. Handler Layer

The handler layer processes incoming Telegram events.

Handlers are organized by responsibility.

#### 4.1 Command Handlers

**Module:** `handlers/commands.py`

Responsible for processing bot commands.

Supported commands:

| Command | Responsibility |
|---------|----------------|
| `/start` | Start a new booking conversation |
| `/help` | Display help information |
| `/about` | Display information about the bot |
| `/cancel` | Cancel or close the current conversation |
| `/myid` | Display the current Telegram chat ID |

The `/start` command clears the current FSM state
and displays the service selection keyboard.

The `/cancel` command checks the current FSM state.

If a booking has already been saved, cancelling
the conversation does not delete the stored request.

#### 4.2 Booking Handlers

**Module:** `handlers/booking.py`

Responsible for the main booking workflow.

Main handlers:

```python
service_selection_inline()
process_name()
process_phone()
```

Responsibilities:

- Processing service selection callbacks
- Validating selected services
- Collecting customer names
- Collecting phone numbers
- Validating customer input
- Creating booking records
- Calling the storage service
- Calling the notification service
- Sending booking confirmation messages
- Updating FSM states

The booking handler coordinates the workflow.

Storage and notification operations are delegated
to functions in the `services` package.

#### 4.3 Continue Booking Handlers

**Module:** `handlers/continue_booking.py`

Responsible for handling customer decisions
after a booking request has been saved.

Main handlers:

```python
process_continue_inline()
process_continue_text()
```

The user can choose:

- Yes: start another booking request.
- No: finish the conversation.

Unexpected text input triggers a message
asking the user to select Yes or No.

---

### 5. Service Layer

The service layer contains supporting functionality
used by the booking handlers.

#### 5.1 Input Validation

**Module:** `services/validation.py`

Main function:

```python
validate_phone()
```

The validation service checks whether a submitted
phone number matches the application's accepted format.

Invalid phone numbers are rejected before booking storage.

#### 5.2 Booking Storage

**Module:** `services/booking_storage.py`

Main function:

```python
save_booking()
```

The storage service persists booking requests
in a local JSON file.

The booking handler creates a dictionary containing
customer and booking information.

The dictionary is passed to the storage service.

Each new booking has the following fields:

```python
{
    "user_id": 123456789,
    "username": "example_user",
    "service": "Haircut",
    "customer_name": "Alex",
    "phone": "+306912345678",
    "status": "new",
    "created_at": "2026-01-01T12:00:00"
}
```

The example above uses fictional customer information.

JSON storage was selected for its simplicity
and suitability for the initial version.

The current implementation does not provide
database transactions or a dedicated concurrency
control mechanism.

#### 5.3 Administrator Notifications

**Module:** `services/notifications.py`

Main function:

```python
send_notification_to_admin()
```

The notification service sends booking details
to the administrator through Telegram.

The service receives:

- Bot instance
- Administrator Telegram ID
- Booking data

Notifications are attempted after successful
booking storage.

If notification delivery fails, the booking
handler logs the exception.

The saved booking is not deleted because of
a notification failure.

---

### 6. Finite State Machine

**Module:** `states.py`

The application uses aiogram FSM to control
the booking conversation.

The `Booking` state group contains:

```python
Booking.waiting_for_name
Booking.waiting_for_phone
Booking.waiting_for_continue
```

#### State Transitions

| Current State | Event | Next State |
|---------------|-------|------------|
| None | Valid service selected | waiting_for_name |
| waiting_for_name | Valid name entered | waiting_for_phone |
| waiting_for_phone | Valid phone and successful save | waiting_for_continue |
| waiting_for_continue | Yes selected | None |
| waiting_for_continue | No selected | None |
| Any active state | `/start` | None |
| Any active state | `/cancel` | None |

After choosing Yes, the user receives
the service selection keyboard again.

Invalid input does not intentionally advance
the booking conversation to the next state.

FSM is used to maintain the context
of each user's booking conversation.

---

### 7. Keyboards and Constants

#### Keyboards

**Module:** `keyboards.py`

Contains:

- Available services and prices
- Service selection inline keyboard
- Continue booking inline keyboard

Service selection callbacks use the prefix:

```text
service:
```

Continue booking callbacks use:

```text
booking:yes
booking:no
```

#### Constants

**Module:** `constants.py`

Contains reusable text messages displayed
during the booking conversation.

Examples include:

- Welcome message
- Help message
- Service selection prompt
- Name and phone prompts
- Validation errors
- Booking confirmation
- Cancellation messages

Separating messages from handlers improves
readability and simplifies future text updates.

---

### 8. Booking Request Processing

The main booking process follows these steps:

1. The customer selects a service.
2. The service callback is validated.
3. The selected service is stored in FSM data.
4. The FSM moves to `waiting_for_name`.
5. The customer submits their name.
6. The name is validated and stored in FSM data.
7. The FSM moves to `waiting_for_phone`.
8. The customer submits their phone number.
9. The phone number is validated.
10. The handler retrieves booking information from FSM.
11. A booking dictionary is created.
12. The storage service saves the booking.
13. The notification service attempts to notify the administrator.
14. The customer receives confirmation.
15. The FSM moves to `waiting_for_continue`.
16. The customer can submit another request or finish.

The storage operation must succeed before
the normal booking confirmation is sent.

---

### 9. Error Handling

The application handles several expected error scenarios.

#### Invalid Customer Name

If the customer sends an empty or non-text message,
the bot requests a valid name.

#### Invalid Phone Number

If phone validation fails, the bot sends
an error message and waits for another phone number.

#### Booking Storage Failure

If saving the booking raises an expected exception,
the error is logged.

The customer receives a failure message
instead of the normal booking confirmation.

The FSM remains in the phone collection stage,
allowing another attempt.

#### Administrator Notification Failure

If the notification operation raises an exception,
the error is logged.

The booking remains saved.

The customer can still receive confirmation
because notification delivery is not required
for successful booking storage.

Automatic notification retries are not implemented
in version 1.0.

---

### 10. Logging

Logging is configured centrally in `main.py`.

The application uses:

- File logging
- Console logging

Application modules obtain loggers using:

```python
logger = logging.getLogger(__name__)
```

Logging is used to record:

- Successful booking storage
- Storage failures
- Successful administrator notifications
- Notification failures

Log files are excluded from Git version control.

---

### 11. Configuration and Security

Sensitive configuration is stored
in environment variables.

The `.env` file contains the bot token
and administrator Telegram ID.

The `.env.example` file documents
the required environment variables
without exposing actual credentials.

The `.gitignore` file excludes:

- Environment secrets
- Customer booking data
- Application logs
- Python cache files
- Virtual environments

The current version does not provide
a complete production security framework.

Additional personal data protection measures
are planned for future development.

---

### 12. Architectural Limitations

The current architecture has several limitations.

#### JSON Storage

Local JSON storage does not provide
database-level transaction guarantees.

Concurrent writes and file corruption
require additional protection.

#### Synchronous File Operations

The storage service uses synchronous file operations.

These operations can block the event loop
while the file is being accessed.

#### Notification Reliability

Failed administrator notifications
are logged but not automatically retried.

#### FSM Persistence

The application does not explicitly configure
persistent FSM storage.

With the default in-memory storage,
unfinished conversations are lost
when the application restarts.

#### Deployment

The application is currently designed
to run as a single bot process.

Production deployment, monitoring,
and automated recovery are not yet implemented.

---

### 13. Planned Architectural Improvements

#### Booking Bot 1.5

The next version will focus on reliability:

- Safer JSON file operations
- Backup mechanisms
- Notification retry handling
- Improved exception handling
- Personal data protection
- Deployment configuration
- Monitoring

#### Booking Bot 2.0

The following version will introduce
additional booking management functionality:

- SQLite database
- Calendar-based booking
- Appointment availability checking
- Administrator booking management
- Extended booking statuses

---

### 14. Summary

Telegram Booking Bot 1.0 demonstrates
a modular asynchronous application architecture
using Python and aiogram 3.

The separation between handlers, services,
FSM states, keyboards, and configuration
provides a foundation for future development.

The current version is suitable as an
educational implementation and portfolio project.

Further reliability, security, and deployment
improvements are required before production use.