import os
import tempfile
import json
import logging

def save_booking(booking_data):

    try:
        with open("bookings.json", "r", encoding="utf-8") as file:
            bookings = json.load(file)

            if not isinstance(bookings, list):
                logging.error("Invalid bookings data format. Expected a list.")
                raise ValueError("Invalid bookings data format. Expected a list.")
    except FileNotFoundError:
        bookings = []

    except json.JSONDecodeError as error:
        logging.error("Invalid JSON format: %s", error)
        raise

    bookings.append(booking_data)

    try:

        temp_path = None

        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            delete=False,
            dir="."
        ) as file:

            temp_path = file.name
            
            file.write(json.dumps(bookings, ensure_ascii=False, indent=4))
            file.flush()

            os.fsync(file.fileno())

        os.replace(temp_path, "bookings.json")
        temp_path = None

    except OSError as error: # the file is defended against writing or some other OS-level error occurs
        logging.error("Failed to save booking: %s", error)
        raise

    except TypeError as error:
        logging.error("Failed to serialize booking data: %s", error)
        raise

    finally:
        if temp_path is not None:
            try:
                os.unlink(temp_path)
            except OSError as error:
                logging.warning("Failed to remove temporary file: %s", error)