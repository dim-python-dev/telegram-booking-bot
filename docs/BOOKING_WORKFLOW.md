# Telegram Booking Bot 1.0
## Booking Workflow Documentation

### 1. Overview

Telegram Booking Bot 1.0 provides a structured conversation
for collecting customer booking requests through Telegram.

The application uses aiogram's Finite State Machine (FSM)
to manage the booking process.

The workflow consists of:

1. Service selection
2. Customer name collection
3. Phone number collection and validation
4. Booking request storage
5. Administrator notification
6. Booking confirmation
7. Optional submission of another booking request

The current version collects booking requests.

It does not reserve appointment dates or time slots.

---

### 2. Available Services

The bot provides the following services:

| Service | Price |
|---------|-------|
| Haircut | 20 EUR |
| Manicure | 30 EUR |
| Consultation | 50 EUR |

Customers select services using Telegram inline keyboards.

Service selection callbacks use the following format:

```text
service:<service_name>
```

The selected service must exist in the `SERVICES` dictionary.

Invalid service selections are rejected.

---

### 3. FSM States

The booking process uses the `Booking` state group.

| State | Description |
|-------|-------------|
| None | No active booking conversation |
| `waiting_for_name` | Waiting for the customer's name |
| `waiting_for_phone` | Waiting for the customer's phone number |
| `waiting_for_continue` | Waiting for the decision to create another request |

The application stores temporary booking information
in FSM data.

Temporary data includes:

- Selected service
- Customer name
- Customer phone number

---

### 4. Main Booking Workflow

#### Step 1. Start the Bot

**User action:**

```text
/start
```

**Bot behavior:**

1. Clears the current FSM state and temporary data.
2. Sends the welcome message.
3. Displays the service selection inline keyboard.

**FSM state:**

```text
None
```

#### Step 2. Select a Service

**User action:**

The customer selects an available service.

Example:

```text
Haircut
```

**Bot behavior:**

1. Receives a callback query.
2. Extracts the service name from callback data.
3. Validates the selected service.
4. Stores the service in FSM data.
5. Changes the FSM state to `waiting_for_name`.
6. Removes the service selection keyboard.
7. Displays the selected service price.
8. Requests the customer's name.

**FSM transition:**

```text
None → waiting_for_name
```

#### Step 3. Enter Customer Name

**User action:**

```text
Alex
```

**Bot behavior:**

1. Receives the customer name.
2. Checks that the message contains text.
3. Rejects empty or whitespace-only input.
4. Removes leading and trailing whitespace.
5. Stores the name in FSM data.
6. Changes the FSM state to `waiting_for_phone`.
7. Requests the phone number.

**FSM transition:**

```text
waiting_for_name → waiting_for_phone
```

#### Step 4. Enter Phone Number

**User action:**

```text
+306912345678
```

**Bot behavior:**

1. Receives the phone number.
2. Checks that the message contains text.
3. Validates the phone number using `validate_phone()`.
4. Stores the phone number in FSM data.
5. Retrieves the collected booking information.
6. Creates a booking record.

**FSM state:**

```text
waiting_for_phone
```

The state does not advance until the booking
has been successfully saved.

#### Step 5. Save Booking Request

The booking handler creates a dictionary containing:

```json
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

The values above are fictional examples.

The booking record is passed to:

```python
save_booking(booking_data)
```

If storage succeeds, the application proceeds
to administrator notification.

If storage fails, the application logs the error
and sends a failure message to the customer.

#### Step 6. Notify Administrator

After successful storage, the application calls:

```python
await send_notification_to_admin(
    bot=bot,
    admin_id=admin_id,
    booking_data=booking_data
)
```

The administrator receives a Telegram notification
containing booking details.

If notification delivery fails:

1. The exception is logged.
2. The saved booking remains stored.
3. The workflow continues.

Version 1.0 does not automatically retry
failed administrator notifications.

#### Step 7. Confirm Booking Request

After the storage operation succeeds,
the bot sends a confirmation message.

The confirmation includes:

- Selected service
- Customer name
- Customer phone number

The application then changes the FSM state to:

```text
waiting_for_continue
```

The bot asks whether the customer wants
to submit another booking request.

Two inline buttons are displayed:

- Yes
- No

**FSM transition:**

```text
waiting_for_phone → waiting_for_continue
```

---

### 5. Repeat Booking Workflow

After a successful booking request,
the customer can choose whether to create another request.

#### Option A. Yes

**Callback data:**

```text
booking:yes
```

**Bot behavior:**

1. Acknowledges the callback query.
2. Removes the Yes/No inline keyboard.
3. Clears the current FSM state and temporary data.
4. Displays the service selection keyboard.

**FSM transition:**

```text
waiting_for_continue → None
```

The customer can now select another service.

#### Option B. No

**Callback data:**

```text
booking:no
```

**Bot behavior:**

1. Acknowledges the callback query.
2. Removes the Yes/No inline keyboard.
3. Clears the current FSM state and temporary data.
4. Sends a thank-you message.

**FSM transition:**

```text
waiting_for_continue → None
```

The booking conversation is complete.

---

### 6. Cancellation Workflow

The `/cancel` command allows customers
to stop the current conversation.

#### Scenario A. No Active Booking

**Current state:**

```text
None
```

**User action:**

```text
/cancel
```

**Bot response:**

The bot informs the customer that there is
no active booking conversation.

#### Scenario B. Booking in Progress

**Current state:**

```text
waiting_for_name
```

or:

```text
waiting_for_phone
```

**User action:**

```text
/cancel
```

**Bot behavior:**

1. Clears the FSM state and temporary data.
2. Sends a cancellation message.
3. Removes the reply keyboard, if present.
4. Displays the service selection inline keyboard.

No booking request is intentionally saved
by the cancellation handler.

#### Scenario C. Booking Already Saved

**Current state:**

```text
waiting_for_continue
```

**User action:**

```text
/cancel
```

**Bot behavior:**

1. Clears the FSM state.
2. Removes the reply keyboard, if present.
3. Informs the customer that the booking
   request has already been saved.

The saved booking request is not deleted.

---

### 7. Invalid Input Handling

#### 7.1 Invalid Customer Name

**Examples:**

- Empty text
- Whitespace-only text
- Non-text message

**Bot behavior:**

1. Sends a message requesting a valid name.
2. Keeps the current FSM state.

**State remains:**

```text
waiting_for_name
```

#### 7.2 Invalid Phone Number

**Examples:**

- Empty text
- Unsupported phone number format
- Non-text message

**Bot behavior:**

1. Sends a validation error or phone prompt.
2. Keeps the current FSM state.

**State remains:**

```text
waiting_for_phone
```

The exact accepted phone number formats
are defined by `validate_phone()`.

#### 7.3 Invalid Service Selection

If the callback contains a service name
not present in the `SERVICES` dictionary:

1. The callback is rejected.
2. The customer receives an error alert.
3. The FSM state does not change.

#### 7.4 Unexpected Text After Booking

**Current state:**

```text
waiting_for_continue
```

If the customer sends text instead of
selecting Yes or No:

1. The bot sends a message requesting a valid choice.
2. The Yes/No inline keyboard is displayed again.
3. The FSM state remains unchanged.

---

### 8. Storage Failure Handling

If `save_booking()` raises an expected exception:

1. The error is logged.
2. The bot sends a failure message.
3. The normal booking confirmation is not sent.
4. The FSM remains in `waiting_for_phone`.

The customer can retry by submitting
their phone number again.

**Important limitation:**

The current version does not provide
a dedicated mechanism for detecting
partially completed file writes.

Storage reliability improvements are planned
for Booking Bot 1.5.

---

### 9. Notification Failure Handling

Administrator notification is attempted
only after the booking has been saved.

If notification delivery raises an exception:

1. The exception is logged.
2. The saved booking remains unchanged.
3. The customer can still receive confirmation.
4. The conversation continues.

There is no automatic notification retry
or delivery tracking mechanism in version 1.0.

---

### 10. State Reset Behavior

The FSM state is cleared when:

- The user sends `/start`.
- The user cancels an active conversation.
- The user selects Yes after a saved booking.
- The user selects No after a saved booking.

Clearing FSM data does not delete
previously saved booking requests.

The default in-memory FSM storage does not
preserve unfinished conversations across
application restarts.

---

### 11. Known Workflow Limitations

The current workflow does not include:

- Appointment date selection
- Appointment time selection
- Availability checking
- Appointment confirmation by an administrator
- Customer booking history
- Automatic reminders
- Booking rescheduling
- Automatic notification retries

These capabilities may be introduced
in future versions.

---

### 12. Planned Improvements

#### Booking Bot 1.5

The next version will focus on reliability:

- Safer JSON storage
- Backup and recovery
- Improved error handling
- Notification retry mechanisms
- Better operational logging
- Personal data protection

#### Booking Bot 2.0

The following version will extend
the booking workflow:

- SQLite storage
- Appointment date and time selection
- Availability management
- Booking status management
- Administrator booking controls

---

### 13. Summary

Telegram Booking Bot 1.0 provides a structured
FSM-based workflow for collecting customer
booking requests.

The application validates user input,
stores booking data, attempts administrator
notification, and allows repeated submissions.

The workflow is suitable for demonstrating
Telegram bot development concepts.

Additional reliability and booking management
features are required for production use.