from django.test import TestCase
from django.urls import reverse, resolve

from users.views import UserLoginView


class UserLoginViewTests(TestCase):
    def user_login_url_use_corect_view(self):
        url = reverse('users:login')
        match = resolve(url)

        self.assertEqual(
                match.func.view_class,
                UserLoginView
        )


