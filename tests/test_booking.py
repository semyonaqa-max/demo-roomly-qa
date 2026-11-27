from datetime import date, timedelta
import pytest
from playwright.sync_api import Page, expect
from pages.booking_page import BookingPage

@pytest.fixture
def booking_page(page: Page, base_url: str):
    booking = BookingPage(page)
    booking.open(base_url)
    return booking


def test_successful_booking(booking_page: BookingPage):
    booking_date = (date.today() + timedelta(days=1)).isoformat()

    booking_page.fill_booking_form(
        room="small",
        booking_date=booking_date,
        start_time="12:00",
        end_time="13:00",
        participants=2,
        name="Test User",
        email="test@example.com",
    )
    booking_page.submit()

    expect(booking_page.status).to_contain_text("Бронирование создано")
    expect(booking_page.status).to_contain_text("Малая")
    expect(booking_page.status).to_contain_text("Test User")
    expect(booking_page.status).to_contain_text(booking_date)
    expect(booking_page.status).to_contain_text("12:00–13:00")


def test_invalid_booking(booking_page: BookingPage):
    booking_date = (date.today() + timedelta(days=1)).isoformat()

    booking_page.fill_booking_form(
        room="small",
        booking_date=booking_date,
        start_time="12:00",
        end_time="13:00",
        participants=5,
        name="Test User",
        email="test@example.com",
    )
    booking_page.submit()

    expect(
        booking_page.page.locator('[data-error-for="participants"]')
    ).to_have_text("В комнате максимум 4 участника.")
    expect(booking_page.status).not_to_contain_text("Бронирование создано")


@pytest.mark.xfail(
    strict=True,
    reason="BUG-04: бронирование длительностью более 4 часов разрешено",
    raises=AssertionError,
)
def test_discovered_defect(booking_page: BookingPage):
    booking_date = (date.today() + timedelta(days=1)).isoformat()

    booking_page.fill_booking_form(
        room="small",
        booking_date=booking_date,
        start_time="12:00",
        end_time="17:00",
        participants=2,
        name="Test User",
        email="test@example.com",
    )
    booking_page.submit()

    expect(booking_page.status).not_to_contain_text("Бронирование создано")
