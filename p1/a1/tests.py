from django.test import TestCase


class RegistrationViewTests(TestCase):
    def test_valid_registration_shows_submitted_student_details(self):
        response = self.client.post(
            '/register/',
            {
                'name': 'Ada Lovelace',
                'roll_number': '12345',
                'email': 'ada@example.com',
                'phone': '1234567890',
                'department': 'CSE',
                'semester': '2',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'output.html')
        self.assertContains(response, 'Ada Lovelace')
        self.assertContains(response, '12345')
        self.assertContains(response, 'ada@example.com')
        self.assertContains(response, '1234567890')
        self.assertContains(response, 'Computer Science and Engineering')
        self.assertContains(response, '2nd Semester')
