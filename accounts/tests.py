from django.test import TestCase
from django.contrib.auth import get_user_model, SESSION_KEY
from django.urls import reverse


User = get_user_model()
PASSWORD = '12345678_Pas'


class AuthenticationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(username='Some_user', password=PASSWORD)

    def test_login_create_session_and_redirect_to_catalog(self):
        response = self.client.post(reverse('accounts:login'), data={
            'username': self.user.username,
            'password': PASSWORD
        })

        self.assertRedirects(response, reverse('posts:index'))
        self.assertEqual(self.client.session[SESSION_KEY], str(self.user.pk))

    def test_rejects_incorrect_password(self):
        response = self.client.post(reverse('accounts:login'), data={
            'username': self.user.username,
            'password': 'wrong_password'
        })

        self.assertEqual(response.status_code, 200)
        errors = response.context['form'].non_field_errors().as_data()
        self.assertEqual([error.code for error in errors], ['invalid_login'])
