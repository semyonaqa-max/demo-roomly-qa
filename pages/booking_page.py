
import logging

from playwright.sync_api import Page


logger = logging.getLogger(__name__)


class BookingPage:
    def __init__(self, page: Page):
        self.page = page

        self.room = page.locator("#room")
        self.date = page.locator("#date")
        self.start_time = page.locator("#start-time")
        self.end_time = page.locator("#end-time")
        self.participants = page.locator("#participants")
        self.name = page.locator("#name")
        self.email = page.locator("#email")
        self.status = page.locator("#form-status")
        self.submit_button = page.get_by_role(
            "button", name="Забронировать"
        )

    def open(self, url: str):
        logger.info("Открытие страницы бронирования")
        self.page.goto(url)

    def fill_booking_form(
        self,
        room: str,
        booking_date: str,
        start_time: str,
        end_time: str,
        participants: int,
        name: str,
        email: str,
    ):
        logger.info(
            "Заполнение формы: комната=%s, дата=%s, время=%s-%s",
            room, booking_date, start_time, end_time
        )

        self.room.select_option(room)
        self.date.fill(booking_date)
        self.start_time.fill(start_time)
        self.end_time.fill(end_time)
        self.participants.fill(str(participants))
        self.name.fill(name)
        self.email.fill(email)

    def submit(self):
        logger.info("Отправка формы бронирования")
        self.submit_button.click()
