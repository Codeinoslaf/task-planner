from django.test import TestCase

# Create your tests here.
class SimpleWebsiteTests(TestCase):
    def test_homepage_status_code(self):
        """
        Проверяем, что главная страница (URL '/') 
        доступна и возвращает статус 302 - так как пользователь не авторизован.
        """
        response = self.client.get('/')
        self.assertEqual(response.status_code, 302)

