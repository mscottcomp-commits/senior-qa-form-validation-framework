class FormPage:
    """
    Page Object Model for the QA Contact Form.
    This keeps page locators and form actions organized in one place.
    """

    def __init__(self, page):
        self.page = page

        self.full_name_input = "#fullName"
        self.email_input = "#email"
        self.phone_input = "#phone"
        self.reason_dropdown = "#reason"
        self.message_input = "#message"
        self.submit_button = "button[type='submit']"

        self.name_error = "#nameError"
        self.email_error = "#emailError"
        self.phone_error = "#phoneError"
        self.reason_error = "#reasonError"
        self.message_error = "#messageError"
        self.success_message = "#successMessage"
        self.heading = "h1"

    def submit_blank_form(self):
        self.page.click(self.submit_button)

    def complete_form(self, full_name, email, phone, reason, message):
        self.page.fill(self.full_name_input, full_name)
        self.page.fill(self.email_input, email)
        self.page.fill(self.phone_input, phone)
        self.page.select_option(self.reason_dropdown, reason)
        self.page.fill(self.message_input, message)
        self.page.click(self.submit_button)

    def get_text(self, locator):
        return self.page.locator(locator).inner_text()

    def is_visible(self, locator):
        return self.page.locator(locator).is_visible()