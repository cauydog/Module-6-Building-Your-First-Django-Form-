from django.test import TestCase
from django.urls import reverse

class StudentInformationTests(TestCase):
    def setUp(self):
        self.url = reverse('students:information')
        self.valid_data = {
            'student_name': 'Alex Smith', 'student_id': 'S12345',
            'major': 'Software Development', 'class_standing': 'Junior',
            'programming_languages': ['Python', 'SQL'],
            'graduation_year': '2028', 'comments': 'Enjoys programming.',
        }

    def test_get_form(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'students/form.html')
        self.assertContains(response, 'Student Name')

    def test_valid_post_shows_results(self):
        response = self.client.post(self.url, self.valid_data)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'students/results.html')
        self.assertContains(response, 'Alex Smith')
        self.assertContains(response, 'Python')
        self.assertContains(response, 'SQL')

    def test_missing_name_is_rejected(self):
        data = {**self.valid_data, 'student_name': '   '}
        response = self.client.post(self.url, data)
        self.assertTemplateUsed(response, 'students/form.html')
        self.assertContains(response, 'Student Name cannot be blank.')

    def test_missing_id_is_rejected(self):
        data = {**self.valid_data, 'student_id': '   '}
        response = self.client.post(self.url, data)
        self.assertTemplateUsed(response, 'students/form.html')
        self.assertContains(response, 'Student ID cannot be blank.')
