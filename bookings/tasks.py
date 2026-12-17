import asyncio
import logging
from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)

async def send_reservation_confirmation_async(recipient_email, room_name, title, booking_date, start_time):
    await asyncio.sleep(0.05)
    subject = f"MeetHub Booking Confirmed: {title}"
    message = (
        f"Your reservation for '{room_name}' on {booking_date} at {start_time} is confirmed.\n"
        f"Thank you for using MeetHub!"
    )
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [recipient_email],
    )
    logger.info("Async confirmation email dispatched to %s", recipient_email)

def trigger_reservation_email(reservation):
    coro = send_reservation_confirmation_async(
        reservation.organizer.email,
        reservation.room.name,
        reservation.title,
        reservation.date,
        reservation.start_time,
    )
    try:
        loop = asyncio.get_running_loop()
        loop.create_task(coro)
    except RuntimeError:
        asyncio.run(coro)

