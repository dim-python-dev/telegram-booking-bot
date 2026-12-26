# Telegram Booking Bot 1.0
## Technical Decisions

### 1. Purpose

This document records the main technical decisions
made during the development of Telegram Booking Bot 1.0.

It explains:

- The technologies selected for the project
- The reasons behind architectural decisions
- The benefits of the current implementation
- The limitations and trade-offs
- Potential improvements for future versions

The project was developed as an educational application
focused on Python backend development and Telegram bot architecture.

The decisions described below reflect the requirements
and scope of version 1.0.

---

### 2. Python as the Main Programming Language

**Decision:** Use Python.

**Rationale:**

Python provides readable syntax and supports asynchronous
programming through `asyncio`.

It also has a mature ecosystem of libraries for Telegram
bot development and backend applications.

Python was selected to support practical learning
of backend programming concepts.

**Benefits:**

- Readable and maintainable syntax
- Support for asynchronous programming
- Extensive library ecosystem
- Suitable for rapid prototyping
- Opportunities for future backend development

**Trade-offs:**

- Requires dependency and environment management
- Synchronous operations can block asynchronous workflows
- Runtime errors require appropriate validation and testing

**Future considerations:**

Continue using Python for Booking Bot 1.5 and 2.0.

---

### 3. aiogram 3 for Telegram Integration

**Decision:** Use aiogram 3.

**Rationale:**

aiogram provides an asynchronous framework
for interacting with the Telegram Bot API.

It supports routers, filters, callback queries,
middlewares, and FSM-based conversations.

These features match the requirements
of the booking workflow.

**Benefits:**

- Native asynchronous handlers
- Modular routing
- Built-in FSM support
- Telegram inline keyboard integration
- Dependency injection mechanisms

**Trade-offs:**

- Requires understanding of asynchronous programming
- Framework-specific APIs introduce a learning curve
- Framework upgrades may require code changes

**Future considerations:**

Continue using aiogram 3 while reviewing
compatibility when updating dependencies.

---

### 4. Finite State Machine for Conversation Management

**Decision:** Use aiogram FSM.

**Rationale:**

The booking process requires customers
to provide information in a specific order.

The FSM makes it possible to track
the current stage of the conversation.

Implemented states:

```python
Booking.waiting_for_name
Booking.waiting_for_phone
Booking.waiting_for_continue
```

**Benefits:**

- Predictable conversation flow
- Clear separation of input stages
- Easier input validation
- Support for cancellation and repeated requests

**Trade-offs:**

- Requires explicit state transitions
- Unexpected input must be handled
- In-memory FSM data is not persistent across restarts

**Future considerations:**

Evaluate persistent FSM storage
if production requirements demand
conversation recovery after restarts.

---

### 5. Router-Based Handler Architecture

**Decision:** Organize Telegram handlers using aiogram Routers.

**Rationale:**

The initial implementation placed multiple handlers
in `main.py`.

As the project grew, the handlers were moved
into separate modules.

Current handler modules:

```text
handlers/
├── commands.py
├── booking.py
└── continue_booking.py
```

**Benefits:**

- Improved separation of responsibilities
- Smaller and more readable modules
- Easier maintenance
- Better support for future features
- Simplified router registration

**Trade-offs:**

- Requires managing multiple modules
- Router registration order must be considered
- Shared dependencies require consistent configuration

**Future considerations:**

Keep handlers focused on Telegram event processing.

Move additional business logic into services
when the application becomes more complex.

---

### 6. Service Layer for Supporting Operations

**Decision:** Separate supporting functionality
into a `services` package.

Current services:

```text
services/
├── validation.py
├── booking_storage.py
└── notifications.py
```

**Rationale:**

Input validation, data storage, and notifications
have different responsibilities.

Separating these operations from Telegram handlers
reduces duplication and improves readability.

**Benefits:**

- Clearer code organization
- Reusable functions
- Easier debugging
- Better foundation for future refactoring

**Trade-offs:**

- Additional modules increase project structure complexity
- Some workflow coordination remains in handlers

**Future considerations:**

Consider introducing a dedicated booking service
if the workflow becomes significantly more complex.

---

### 7. JSON for Booking Storage

**Decision:** Store booking requests in a local JSON file.

**Rationale:**

Version 1.0 focuses on learning how to persist
structured data without introducing a database.

JSON is human-readable and supported
by Python's standard library.

**Benefits:**

- Simple implementation
- No database server required
- Easy inspection of saved records
- Suitable for a small educational application

**Trade-offs:**

- No database transactions
- Concurrent writes require additional protection
- File corruption may affect stored records
- Searching and updating records becomes less convenient
- Backup and recovery require separate implementation

**Future considerations:**

Booking Bot 1.5 will focus on safer JSON operations
and backup mechanisms.

Booking Bot 2.0 is planned to introduce SQLite.

---

### 8. Synchronous JSON File Operations

**Decision:** Use synchronous file operations
in the initial storage implementation.

**Rationale:**

Synchronous file operations simplify the first
implementation of booking persistence.

The initial project has a limited scope
and does not target high request volumes.

**Benefits:**

- Simple implementation
- Easy debugging
- No additional asynchronous file library required

**Trade-offs:**

- File operations may block the event loop
- Concurrent access requires additional coordination
- Large files may increase processing time

**Future considerations:**

Review storage operations during Booking Bot 1.5.

Consider safer file writing strategies
and appropriate concurrency controls.

---

### 9. Environment Variables for Configuration

**Decision:** Store sensitive configuration
in environment variables loaded through `python-dotenv`.

Required variables:

```env
BOT_TOKEN=your_telegram_bot_token
ADMIN_ID=your_telegram_admin_id
```

**Rationale:**

Credentials should not be hardcoded
into application source files.

The `.env` file contains local configuration,
while `.env.example` documents required variables.

**Benefits:**

- Separation of configuration and source code
- Reduced risk of accidental credential exposure
- Easier environment-specific configuration
- Simpler deployment preparation

**Trade-offs:**

- Requires correct environment setup
- Missing or invalid values can prevent startup
- Local secret files still require protection

**Future considerations:**

Review secret management requirements
before production deployment.

---

### 10. Dependency Injection for Administrator Configuration

**Decision:** Pass the administrator ID
through aiogram's polling context.

Implementation:

```python
await dp.start_polling(
    bot,
    admin_id=ADMIN_ID
)
```

The booking handler receives:

```python
async def process_phone(
    message: Message,
    state: FSMContext,
    bot: Bot,
    admin_id: int
):
```

**Rationale:**

This avoids importing configuration
directly from the application entry point.

**Benefits:**

- Reduced coupling between modules
- Clearer handler dependencies
- Easier configuration changes
- Better foundation for isolated testing

**Trade-offs:**

- Dependencies must be registered correctly
- Missing dependencies may cause runtime errors

**Future considerations:**

Continue using dependency injection
for shared application services.

---

### 11. Local Logging

**Decision:** Use Python's built-in `logging` module.

**Rationale:**

The application needs a way to record
successful operations and unexpected failures.

Logging is configured centrally in `main.py`.

Logs are written to:

- Console
- Local log file

**Benefits:**

- Easier debugging
- Error tracebacks
- Operational visibility
- No external logging service required

**Trade-offs:**

- Log files require management
- Sensitive data must not be logged
- Local logs may be lost if the host fails
- No centralized monitoring

**Future considerations:**

Introduce log rotation and improve
operational monitoring during Booking Bot 1.5.

---

### 12. Save Before Notification

**Decision:** Save booking requests before
sending administrator notifications.

**Rationale:**

Booking persistence is the primary operation.

Notification delivery is a secondary operation.

The workflow follows this order:

1. Validate customer information.
2. Create booking data.
3. Save the booking request.
4. Attempt administrator notification.
5. Send confirmation to the customer.

**Benefits:**

- Notification failure does not delete saved data
- Booking storage errors prevent normal confirmation
- Storage and notification errors are handled separately

**Trade-offs:**

- Notification failures may leave administrators unaware
  of saved requests
- There is no automatic notification retry mechanism
- Delivery status is not tracked persistently

**Future considerations:**

Introduce notification retry handling
and delivery tracking in Booking Bot 1.5.

---

### 13. Inline Keyboards for User Interaction

**Decision:** Use Telegram inline keyboards
for service selection and repeat booking decisions.

**Rationale:**

Inline buttons provide predefined choices
and reduce the need for free-text input.

**Benefits:**

- Simpler user interaction
- Fewer invalid selections
- Clear callback-based navigation
- Better control of the conversation flow

**Trade-offs:**

- Callback queries require validation
- Old messages may contain outdated buttons
- Telegram API errors require handling

**Future considerations:**

Improve callback handling
and outdated-button behavior
in future versions.

---

### 14. Local Development with Long Polling

**Decision:** Use Telegram long polling.

**Rationale:**

Long polling allows the application
to receive Telegram updates without
configuring a public webhook endpoint.

This simplifies local development.

**Benefits:**

- Easy local setup
- No public HTTPS endpoint required
- Suitable for learning and development
- Straightforward application startup

**Trade-offs:**

- Requires a continuously running process
- Requires process monitoring in production
- Restart and recovery behavior must be managed

**Future considerations:**

Evaluate deployment requirements
before selecting a production hosting strategy.

Long polling may remain appropriate
depending on operational needs.

---

### 15. Deferred Automated Testing

**Decision:** Focus on manual testing
during the initial educational version.

**Rationale:**

The first development phase prioritized
understanding Python, aiogram, FSM,
and application architecture.

Automated testing was intentionally deferred
as a separate learning topic.

**Benefits:**

- Reduced initial learning complexity
- More time spent understanding core functionality
- Faster development of the initial prototype

**Trade-offs:**

- Increased risk of regressions
- Manual verification requires additional effort
- Refactoring is less protected against unexpected changes

**Future considerations:**

Introduce automated testing
as a separate learning topic.

Prioritize tests for validation,
storage, and critical booking workflows.

---

### 16. Versioning and Development Strategy

**Decision:** Develop the application incrementally.

Planned versions:

| Version | Focus |
|---------|-------|
| 1.0 | Booking request collection |
| 1.5 | Reliability and production preparation |
| 2.0 | Database and appointment management |

**Rationale:**

Incremental development allows new concepts
to be introduced without making the project
unnecessarily complex.

Each version focuses on a specific set
of engineering challenges.

---

### 17. Summary

Telegram Booking Bot 1.0 was designed
as a modular application with the architecture prioritizing:

- Simplicity
- Readability
- Separation of responsibilities
- Incremental development
- Practical Python learning

The current technical decisions are appropriate
for the scope of the initial version.

However, several limitations must be addressed
before the application can be considered
production-ready.

Booking Bot 1.5 will focus on improving
reliability, data safety, and operational readiness.

Booking Bot 2.0 will extend the application
with database-backed appointment management.