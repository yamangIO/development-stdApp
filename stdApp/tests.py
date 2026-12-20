from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentCrudTests(TestCase):
    def setUp(self):
        self.student_data = {
            'student_id': 'STU-001',
            'full_name': 'Ada Lovelace',
            'email': 'ada@example.com',
            'phone': '555-0100',
            'course': 'Computer Science',
        }

    def test_create_student(self):
        response = self.client.post(reverse('index'), self.student_data)

        self.assertRedirects(response, reverse('index'))
        self.assertTrue(Student.objects.filter(student_id='STU-001').exists())

    def test_read_student_on_index(self):
        Student.objects.create(**self.student_data)

        response = self.client.get(reverse('index'))

        self.assertContains(response, 'Ada Lovelace')
        self.assertContains(response, 'STU-001')

    def test_update_student(self):
        student = Student.objects.create(**self.student_data)
        updated_data = {**self.student_data, 'full_name': 'Ada Byron'}

        response = self.client.post(
            reverse('edit_student', args=[student.pk]),
            updated_data,
        )

        self.assertRedirects(response, reverse('index'))
        student.refresh_from_db()
        self.assertEqual(student.full_name, 'Ada Byron')

    def test_delete_student(self):
        student = Student.objects.create(**self.student_data)

        response = self.client.post(
            reverse('delete_student', args=[student.pk]),
        )

        self.assertRedirects(response, reverse('index'))
        self.assertFalse(Student.objects.filter(pk=student.pk).exists())
