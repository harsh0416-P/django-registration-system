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

    @patch('a1.views.list_students')
    @patch('a1.views.save_student')
    def test_valid_registration_saves_and_shows_student_details(
        self,
        save_student,
        list_students,
    ):
        list_students.return_value = [{
            **self.registration_data,
            'department_display': 'Computer Science and Engineering',
            'semester_display': '2nd Semester',
        }]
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
        self.assertContains(response, '<table', html=False)
        self.assertContains(response, 'Add another student')
        save_student.assert_called_once()
        list_students.assert_called_once()

    @patch('a1.views.list_students')
    @patch('a1.views.save_student')
    def test_registration_table_shows_multiple_students(
        self,
        save_student,
        list_students,
    ):
        first_student = {
            **self.registration_data,
            'department_display': 'Computer Science and Engineering',
            'semester_display': '2nd Semester',
        }
        second_student = {
            **self.registration_data,
            'name': 'Grace Hopper',
            'roll_number': '67890',
            'email': 'grace@example.com',
            'department_display': 'Mechanical Engineering',
            'semester_display': '3rd Semester',
        }
        list_students.return_value = [first_student, second_student]

        response = self.client.post('/register/', self.registration_data)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ada Lovelace')
        self.assertContains(response, 'Grace Hopper')
        self.assertContains(response, 'grace@example.com')
        self.assertContains(response, 'Add another student')
        save_student.assert_called_once()
        list_students.assert_called_once()

    @patch('a1.views.list_students', side_effect=PyMongoError('connection failed'))
    @patch('a1.views.save_student')
    def test_saved_student_is_shown_if_existing_students_cannot_be_loaded(
        self,
        save_student,
        list_students,
    ):
        response = self.client.post('/register/', self.registration_data)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'output.html')
        self.assertContains(response, 'Ada Lovelace')
        self.assertContains(
            response,
            'Your student details were saved, but we could not load the other registrations right now.',
        )
        save_student.assert_called_once()
        list_students.assert_called_once()

    @patch('a1.views.save_student', side_effect=PyMongoError('connection failed'))
    def test_database_error_keeps_registration_form_and_shows_error(self, save_student):
        response = self.client.post('/register/', self.registration_data)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'register.html')
        self.assertContains(
            response,
            'We could not save your registration right now. Please try again later.',
        )
