
import unittest
from app import app, tasks

class TaskManagerTests(unittest.TestCase):

    def setUp(self):
        app.testing = True
        self.client = app.test_client()
        tasks.clear()

    def test_home_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_add_task(self):
        response = self.client.post(
            '/add',
            data={'task': 'Complete assignment'}
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]['name'], 'Complete assignment')

    def test_complete_task(self):
        tasks.append({'name': 'Study Jenkins', 'completed': False})
        self.client.get('/complete/0')
        self.assertTrue(tasks[0]['completed'])

    def test_delete_task(self):
        tasks.append({'name': 'Delete me', 'completed': False})
        self.client.get('/delete/0')
        self.assertEqual(len(tasks), 0)

    def test_invalid_task_id(self):
        response = self.client.get('/complete/100')
        self.assertEqual(response.status_code, 302)

if __name__ == '__main__':
    unittest.main()
