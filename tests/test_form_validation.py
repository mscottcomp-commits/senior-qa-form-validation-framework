from pathlib import Path
from playwright.sync_api import sync_playwright
from pages.form_page import FormPage


def get_form_url():
    """
    Builds the local file path for the test form.
    This allows Playwright to open our local HTML page.
    """
    form_path = Path(__file__).parent.parent / "app" / "form.html"
    return form_path.resolve().as_uri()


def test_empty_form_shows_required_field_errors():
    """
    QA value:
    Verifies the form does not allow a blank submission.
    This protects the business from receiving incomplete customer data.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        form_page = FormPage(page)

        page.goto(get_form_url())
        form_page.submit_blank_form()

        assert form_page.get_text(form_page.name_error) == "Full Name is required."
        assert form_page.get_text(form_page.email_error) == "Email is required."
        assert form_page.get_text(form_page.phone_error) == "Phone is required."
        assert form_page.get_text(form_page.reason_error) == "Reason for Contact is required."
        assert form_page.get_text(form_page.message_error) == "Message is required."

        browser.close()


def test_invalid_email_shows_validation_error():
    """
    QA value:
    Verifies the form rejects an incorrectly formatted email address.
    This protects the business from collecting unusable contact information.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        form_page = FormPage(page)

        page.goto(get_form_url())

        form_page.complete_form(
            full_name="Michael Scott",
            email="invalidemail",
            phone="1234567890",
            reason="support",
            message="Testing invalid email validation."
        )

        assert form_page.get_text(form_page.email_error) == "Enter a valid email address."
        assert form_page.get_text(form_page.success_message) == ""

        browser.close()


def test_invalid_phone_shows_validation_error():
    """
    QA value:
    Verifies the form rejects phone numbers that are too short.
    This helps prevent bad customer contact data from entering the system.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        form_page = FormPage(page)

        page.goto(get_form_url())

        form_page.complete_form(
            full_name="Michael Scott",
            email="michael@test.com",
            phone="12345",
            reason="billing",
            message="Testing invalid phone validation."
        )

        assert form_page.get_text(form_page.phone_error) == "Phone must be at least 10 digits."
        assert form_page.get_text(form_page.success_message) == ""

        browser.close()


def test_valid_form_submission_shows_success_message():
    """
    QA value:
    Verifies the form accepts valid customer information.
    This confirms the happy path works for a normal user submission.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        form_page = FormPage(page)

        page.goto(get_form_url())

        form_page.complete_form(
            full_name="Michael Scott",
            email="michael@test.com",
            phone="1234567890",
            reason="general",
            message="This is a valid test message."
        )

        assert form_page.get_text(form_page.success_message) == "Form submitted successfully."
        assert form_page.get_text(form_page.name_error) == ""
        assert form_page.get_text(form_page.email_error) == ""
        assert form_page.get_text(form_page.phone_error) == ""
        assert form_page.get_text(form_page.reason_error) == ""
        assert form_page.get_text(form_page.message_error) == ""

        browser.close()


def test_form_displays_correctly_on_mobile_viewport():
    """
    QA value:
    Verifies the form is usable on a mobile-sized screen.
    This supports responsive testing for users on phones or small devices.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 390, "height": 844})
        form_page = FormPage(page)

        page.goto(get_form_url())

        assert form_page.get_text(form_page.heading) == "QA Contact Form"
        assert form_page.is_visible(form_page.full_name_input)
        assert form_page.is_visible(form_page.email_input)
        assert form_page.is_visible(form_page.phone_input)
        assert form_page.is_visible(form_page.reason_dropdown)
        assert form_page.is_visible(form_page.message_input)
        assert form_page.is_visible(form_page.submit_button)

        browser.close()
def test_reason_dropdown_is_required():
    """
    QA value:
    Verifies the form does not allow submission when the dropdown is left blank.
    This protects the business from receiving incomplete reason/category data.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        form_page = FormPage(page)

        page.goto(get_form_url())

        form_page.complete_form(
            full_name="Michael Scott",
            email="michael@test.com",
            phone="1234567890",
            reason="",
            message="Testing dropdown required validation."
        )

        assert form_page.get_text(form_page.reason_error) == "Reason for Contact is required."
        assert form_page.get_text(form_page.success_message) == ""

        browser.close()
def test_message_field_is_required():
    """
    QA value:
    Verifies the form does not allow submission when the message field is blank.
    This protects the business from receiving incomplete customer inquiries.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        form_page = FormPage(page)

        page.goto(get_form_url())

        form_page.complete_form(
            full_name="Michael Scott",
            email="michael@test.com",
            phone="1234567890",
            reason="support",
            message=""
        )

        assert form_page.get_text(form_page.message_error) == "Message is required."
        assert form_page.get_text(form_page.success_message) == ""

        browser.close()
def test_validation_errors_clear_after_correcting_form_data():
    """
    QA value:
    Verifies validation errors clear after the user corrects the form data.
    This confirms the form can recover from a failed submission attempt.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        form_page = FormPage(page)

        page.goto(get_form_url())

        form_page.submit_blank_form()

        assert form_page.get_text(form_page.name_error) == "Full Name is required."
        assert form_page.get_text(form_page.email_error) == "Email is required."
        assert form_page.get_text(form_page.phone_error) == "Phone is required."
        assert form_page.get_text(form_page.reason_error) == "Reason for Contact is required."
        assert form_page.get_text(form_page.message_error) == "Message is required."

        form_page.complete_form(
            full_name="Michael Scott",
            email="michael@test.com",
            phone="1234567890",
            reason="general",
            message="Correcting the form after validation errors."
        )

        assert form_page.get_text(form_page.success_message) == "Form submitted successfully."
        assert form_page.get_text(form_page.name_error) == ""
        assert form_page.get_text(form_page.email_error) == ""
        assert form_page.get_text(form_page.phone_error) == ""
        assert form_page.get_text(form_page.reason_error) == ""
        assert form_page.get_text(form_page.message_error) == ""

        browser.close()