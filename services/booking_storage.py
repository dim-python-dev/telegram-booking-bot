import json
import logging

def save_booking(booking_data):

    try:
        with open("bookings.json", "r", encoding="utf-8") as file:
            bookings = json.load(file)

            if not isinstance(bookings, list):
                logging.error("Invalid bookings data format. Expected a list.")
                bookings = []
    except FileNotFoundError:
        bookings = []

    except json.JSONDecodeError as error:
            logging.error(f"Invalid JSON format: %s", error)
            raise
    
    bookings.append(booking_data)

    try:
        with open("bookings.json", "w", encoding="utf-8") as file:
            json.dump(bookings, file, ensure_ascii=False, indent=4)
    except OSError as error: # the file is defended against writing or some other OS-level error occurs
        raise