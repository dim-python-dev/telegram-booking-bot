# Telegram Booking Bot 1.0
## Known Limitations

### 1. Purpose

This document describes the known limitations
and potential reliability risks of Telegram Booking Bot 1.0.

The application was developed as an educational project
focused on Python, aiogram 3, asynchronous programming,
and modular Telegram bot architecture.

The current implementation supports booking request collection,
but it has not yet been prepared for production use.

This document provides a starting point for the reliability
improvements planned for Booking Bot 1.5.

---

### 2. Limitation Summary

| ID | Area | Limitation | Priority |
|----|------|------------|----------|
| LIM-001 | Storage | JSON writes lack explicit concurrency protection | High |
| LIM-002 | Storage | No verified atomic-write strategy | High |
| LIM-003 | Storage | No automated backup and recovery | High |
| LIM-004 | Notifications | Failed notifications are not retried | High |
| LIM-005 | Notifications | Notification delivery status is not persisted | Medium |
| LIM-006 | FSM | Conversation state is not persistent | Medium |
| LIM-007 | Validation | Input validation requires further review | Medium |
| LIM-008 | Error handling | Recovery from partial failures is limited | High |
| LIM-009 | Logging | No log rotation or centralized monitoring | Medium |
| LIM-010 | Security | Personal data protection requires improvement | High |
| LIM-011 | Deployment | No production deployment configuration | High |
| LIM-012 | Testing | No automated regression test suite | Medium |
| LIM-013 | Functionality | No appointment scheduling | Planned for 2.0 |
| LIM-014 | Administration | No booking management interface | Planned for 2.0 |

Priorities are preliminary and will be reviewed
during the Booking Bot 1.5 reliability audit.

---

### 3. Storage Limitations

#### LIM-001: Concurrent JSON Writes

**Current implementation**

Booking requests are stored in a local JSON file.

The storage service uses synchronous file operations.

**Potential problem**

If multiple operations access the same file,
data may be overwritten or become inconsistent.

**Possible consequences**

- Lost booking requests
- Inconsistent stored data
- Storage errors

**Planned improvement**

Introduce explicit coordination for booking writes.

Review how concurrent booking requests
are processed by the application.

**Priority:** High

---

#### LIM-002: Atomic File Writing

**Current implementation**

The existing storage implementation has not been
verified to provide atomic file replacement.

**Potential problem**

An interruption during file writing may leave
the booking file incomplete or corrupted.

**Possible consequences**

- Invalid JSON
- Loss of stored booking records
- Application errors during subsequent reads

**Planned improvement**

Evaluate a safer write strategy using:

1. Temporary files
2. File flushing
3. Atomic replacement where supported
4. Recovery procedures

**Priority:** High

---

#### LIM-003: Backup and Recovery

**Current implementation**

The application does not implement
an automated backup mechanism.

**Potential problem**

If the JSON file is accidentally deleted,
damaged, or overwritten, stored booking
requests may become unavailable.

**Planned improvement**

Implement:

- Backup creation
- Backup retention rules
- Recovery procedures
- Backup integrity checks

**Priority:** High

---

### 4. Notification Limitations

#### LIM-004: Notification Retry Mechanism

**Current implementation**

After saving a booking request,
the application attempts to notify the administrator.

If notification delivery raises an exception,
the error is logged.

**Potential problem**

Temporary Telegram API or network failures
may prevent the administrator from receiving
a booking notification.

**Planned improvement**

Introduce a controlled retry mechanism.

Retries should avoid generating unnecessary
duplicate notifications.

**Priority:** High

---

#### LIM-005: Notification Delivery Tracking

**Current implementation**

The application does not persist
notification delivery status.

**Potential problem**

The administrator may not know that
a saved booking request was not delivered.

**Planned improvement**

Track notification states such as:

- Pending
- Sent
- Failed

**Priority:** Medium

---

### 5. FSM Limitations

#### LIM-006: Non-Persistent Conversation State

**Current implementation**

The application does not explicitly configure
persistent FSM storage.

**Potential problem**

With the default in-memory storage,
unfinished booking conversations are lost
when the bot process restarts.

**Possible consequences**

- Interrupted customer conversations
- Lost temporary input
- Confusing user experience

**Planned improvement**

Evaluate persistent FSM storage
if required by operational needs.

**Priority:** Medium

---

### 6. Validation Limitations

#### LIM-007: Input Validation

**Current implementation**

The application validates customer names
and phone numbers.

However, validation rules have not been
comprehensively reviewed.

**Potential problems**

- Unexpected input formats
- Excessively long customer names
- Unsupported phone number formats
- Inconsistent phone number formatting

**Planned improvement**

Review validation rules and define
clear input requirements.

Consider normalization and input length limits.

**Priority:** Medium

---

### 7. Error Handling Limitations

#### LIM-008: Partial Failure Recovery

**Current implementation**

The application handles expected storage errors
and notification exceptions.

However, the workflow does not provide
a complete recovery strategy for partial failures.

**Potential problems**

- A booking may be saved while notification fails.
- A customer may retry after an uncertain save result.
- Duplicate booking requests may be created.

**Planned improvement**

Define clear recovery behavior for:

- Storage failures
- Notification failures
- Repeated customer submissions
- Unexpected process interruptions

Consider introducing unique booking identifiers.

**Priority:** High

---

### 8. Logging and Monitoring Limitations

#### LIM-009: Logging and Monitoring

**Current implementation**

The application writes logs
to a local file and the console.

**Potential problems**

- Log files may grow indefinitely.
- Important errors may remain unnoticed.
- Local logs may be lost after host failure.
- Sensitive information may be accidentally logged.

**Planned improvement**

Introduce:

- Log rotation
- Structured error reporting
- Basic health monitoring
- Review of sensitive log content

**Priority:** Medium

---

### 9. Security and Privacy Limitations

#### LIM-010: Personal Data Protection

**Current implementation**

The application collects:

- Telegram user ID
- Telegram username
- Customer name
- Phone number

These details are stored locally
in JSON format.

The `.gitignore` file excludes the booking data
and environment configuration from version control.

**Potential problems**

- Unauthorized access to stored customer information
- Excessive data retention
- Insecure backup storage
- Accidental exposure through logs
- Insufficient deletion procedures

**Planned improvement**

Review:

- Access permissions
- Data retention policies
- Secure backup storage
- Personal data deletion procedures
- Applicable privacy requirements

**Priority:** High

---

### 10. Deployment Limitations

#### LIM-011: Production Deployment

**Current implementation**

The application is started manually
using Python and aiogram long polling.

**Potential problems**

- The bot stops when its process terminates.
- Unexpected failures may require manual restart.
- Availability is not monitored.
- Recovery procedures are not documented.

**Planned improvement**

Prepare:

- Deployment configuration
- Automatic process restart
- Environment configuration
- Monitoring
- Operational documentation

**Priority:** High

---

### 11. Testing Limitations

#### LIM-012: Automated Testing

**Current implementation**

The project has primarily been verified
through manual testing.

An automated regression test suite
has not yet been implemented.

**Potential problems**

- Regressions may go unnoticed.
- Refactoring may introduce unexpected behavior.
- Storage and validation edge cases
  may not be consistently verified.

**Planned improvement**

Introduce automated testing
as a separate learning topic.

Prioritize:

- Input validation
- Booking storage
- Failure handling
- Critical booking workflows

**Priority:** Medium

---

### 12. Functional Limitations

#### LIM-013: Appointment Scheduling

**Current implementation**

The bot collects booking requests
without selecting appointment dates or times.

**Planned improvement**

Booking Bot 2.0 will introduce:

- Appointment date selection
- Appointment time selection
- Availability checking
- Calendar-based workflows

---

#### LIM-014: Administrator Booking Management

**Current implementation**

The administrator receives notifications
but does not have a dedicated booking
management interface.

**Planned improvement**

Booking Bot 2.0 will introduce:

- Booking lists
- Booking status updates
- Booking confirmation
- Booking cancellation
- Availability management

---

### 13. Improvement Priorities

Booking Bot 1.5 will prioritize
reliability and operational safety.

#### Phase 1: Data Reliability

- Review JSON storage
- Prevent unsafe concurrent writes
- Improve file-writing reliability
- Introduce backup and recovery

#### Phase 2: Notification Reliability

- Implement notification retries
- Track delivery status
- Review duplicate notification risks

#### Phase 3: Application Reliability

- Improve error handling
- Review input validation
- Improve logging and monitoring

#### Phase 4: Operational Readiness

- Review personal data protection
- Prepare deployment configuration
- Document operational procedures

---

### 14. Definition of Done for Booking Bot 1.5

Booking Bot 1.5 should be considered complete
when the following goals have been verified:

- Booking storage is protected against
  identified concurrent-write risks.
- File writes use a reviewed failure-safe strategy.
- Backups can be created and restored.
- Notification failures have a defined retry policy.
- Important application failures are logged.
- Personal data handling has been reviewed.
- Deployment and restart procedures are documented.
- Critical workflows have been manually verified.
- Known limitations are updated to reflect
  the new implementation.

Completion of these goals does not automatically
guarantee production readiness.

A separate review against actual business
requirements will still be necessary.

---

### 15. Summary

Telegram Booking Bot 1.0 provides
a functional implementation
of a Telegram booking request workflow.

The main limitations relate to:

- Data reliability
- Notification delivery
- Error recovery
- Security and privacy
- Deployment and monitoring

Booking Bot 1.5 will address
the most important reliability risks.

Booking Bot 2.0 will extend the application
with appointment scheduling and
database-backed booking management.