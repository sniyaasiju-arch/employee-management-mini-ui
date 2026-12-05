from employee import Employee

class Developer(Employee):
    def __init__(self, employee_id, name, email, programming_language):
        super().__init__(employee_id, name, email)
        self.programming_language = programming_language

    def display_details(self):
        details = super().display_details()
        details["programming_language"] = self.programming_language
        return details