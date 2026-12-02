from unittest.mock import patch

from django.test import TestCase
from pymongo.errors import PyMongoError


class RegistrationViewTests(TestCase):
    registration_data = {
        'name': 'Ada Lovelace',
        'roll_number': '12345',
        'email': 'ada@example.com',
        'phone': '1234567890',
        'department': 'CSE',
        'semester': '2',
    }

    @patch('a1.views.save_student')
    def test_valid_registration_saves_and_shows_student_details(self, save_student):
        response = self.client.post(
            '/register/',
            self.registration_data,
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'output.html')
        self.assertContains(response, 'Ada Lovelace')
        self.assertContains(response, '12345')
        self.assertContains(response, 'ada@example.com')
        self.assertContains(response, '1234567890')
        self.assertContains(response, 'Computer Science and Engineering')
        self.assertContains(response, '2nd Semester')
        save_student.assert_called_once()

    @patch('a1.views.save_student', side_effect=PyMongoError('connection failed'))
    def test_database_error_keeps_registration_form_and_shows_error(self, save_student):
        response = self.client.post('/register/', self.registration_data)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'register.html')
        self.assertContains(
            response,
            'We could not save your registration right now. Please try again later.',
        )
