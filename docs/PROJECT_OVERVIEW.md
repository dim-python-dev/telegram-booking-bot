# Telegram Booking Bot 1.0
## Project Overview

### 1. Project Description

Telegram Booking Bot is a Python-based Telegram application
designed to automate the collection of customer booking requests
for small businesses.

The bot allows customers to select a service, view its price,
provide contact information, and submit a booking request
through a structured Telegram conversation.

Each successfully saved booking request is stored locally
in JSON format.

The administrator receives a Telegram notification when a
new booking request is submitted.

The project was developed as a practical learning project
focused on Python backend development, asynchronous programming,
and Telegram bot architecture.

### 2. Business Problem

Small businesses often receive customer inquiries through
messaging applications.

Manually collecting information such as customer names,
phone numbers, and requested services can be repetitive
and time-consuming.

Telegram Booking Bot helps organize this process by guiding
customers through a predefined conversation.

The bot collects the necessary information and forwards
booking details to the administrator.

This reduces the need for manually requesting basic
customer information.

### 3. Target Audience

The application is intended for small service-based businesses.

Potential use cases include:

- Hair salons and barbershops
- Beauty salons
- Consulting services
- Independent service providers
- Small local businesses

The bot can be adapted to different services and pricing
structures.

### 4. Core Features

#### Service Selection

Customers can choose a service using Telegram inline keyboards.

The bot displays the selected service and its price.

#### Customer Information Collection

The bot collects:

- Customer name
- Phone number
- Selected service

Customer input is processed through a structured conversation.

#### Input Validation

The application validates customer input.

Implemented validation includes:

- Checking that the customer name contains text
- Validating the phone number format

Invalid input results in an error message, allowing
the customer to correct the information.

#### Booking Request Storage

Booking requests are stored locally in JSON format.

Each booking record contains:

- Telegram user ID
- Telegram username
- Selected service
- Customer name
- Phone number
- Booking status
- Creation timestamp

New requests are assigned the status `new`.

#### Administrator Notifications

After a booking request is successfully saved,
the application attempts to send a Telegram notification
to the administrator.

The notification contains information about the
submitted booking request.

If notification delivery fails, the error is logged.

The booking request remains saved.

#### Conversation Management

The application uses a Finite State Machine (FSM)
to manage the booking conversation.

The FSM controls the following stages:

1. Waiting for customer name
2. Waiting for phone number
3. Waiting for the customer's decision to submit another request

#### Booking Cancellation

Customers can cancel an unfinished booking conversation
using the `/cancel` command.

If the booking has already been saved, closing the
conversation does not delete the saved booking.

#### Repeated Booking Requests

After submitting a booking request, customers can choose
whether to create another request.

The bot provides Yes/No inline buttons to manage this process.

### 5. Typical Booking Workflow

1. The customer starts the bot using `/start`.
2. The bot displays available services.
3. The customer selects a service.
4. The bot displays the service price.
5. The customer enters their name.
6. The customer enters their phone number.
7. The application validates the information.
8. The booking request is saved in JSON format.
9. The administrator notification is attempted.
10. The customer receives a booking confirmation.
11. The customer can submit another request or finish.

### 6. Technology Stack

The application uses:

- Python
- aiogram 3
- asyncio
- Finite State Machine (FSM)
- JSON
- python-dotenv
- Python logging
- Git and GitHub

### 7. Application Architecture

The project follows a modular architecture.

The application is divided into:

**Application Entry Point**

`main.py`

Responsible for application configuration,
router registration, and bot startup.

**Handlers**

`handlers/`

Contains Telegram message and callback query handlers.

**Services**

`services/`

Contains functionality related to:

- Input validation
- Booking storage
- Administrator notifications

**Conversation States**

`states.py`

Defines the FSM states used during booking.

**Keyboards**

`keyboards.py`

Defines Telegram inline keyboards and available services.

**Constants**

`constants.py`

Contains messages displayed to users.

### 8. Current Limitations

Telegram Booking Bot 1.0 is focused on collecting
booking requests rather than managing confirmed appointments.

The current version does not support:

- Appointment date selection
- Appointment time selection
- Availability checking
- Calendar integration
- Administrator booking management
- Online payments
- Database storage

Booking requests are stored locally in JSON format.

The application does not currently provide automatic
retry mechanisms for failed administrator notifications.

The project has not yet been prepared for reliable
production deployment.

### 9. Future Development

The project will be developed incrementally.

#### Telegram Booking Bot 1.5

The next development phase focuses on reliability.

Planned improvements include:

- Reliability audit
- Safer booking storage
- JSON backup mechanisms
- Notification retry handling
- Improved error handling
- Personal data protection
- Deployment preparation
- Monitoring

#### Telegram Booking Bot 2.0

The following development phase will focus on
appointment management.

Planned improvements include:

- SQLite database integration
- Appointment calendar
- Date and time selection
- Availability management
- Administrator booking management

### 10. Project Status

**Version:** 1.0

**Status:** Completed educational implementation

**Repository:**

https://github.com/dim-python-dev/telegram-booking-bot

The current version demonstrates the implementation
of a Telegram-based booking request workflow.

Additional development is required before using
the application as a production-ready commercial system.