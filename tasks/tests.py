from django.test import TestCase, Client
from django.urls import reverse
from .models import Task


class TaskModelAndViewsTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_empty_task_list(self):
        """Test home page when there are no tasks (Empty State)."""
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No tasks yet.")
        self.assertContains(response, "All Tasks")
        self.assertContains(response, "Todo App")

    def test_add_task(self):
        """Test creating a new task."""
        # GET request to add_task page
        response = self.client.get(reverse('add_task'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Add Task")

        # POST request to create task
        post_data = {
            'title': 'Mohit Work1',
            'description': 'Test Work1',
        }
        response = self.client.post(reverse('add_task'), data=post_data)
        self.assertRedirects(response, reverse('task_list'))

        # Verify task is created in DB
        self.assertEqual(Task.objects.count(), 1)
        task = Task.objects.first()
        self.assertEqual(task.title, 'Mohit Work1')
        self.assertEqual(task.description, 'Test Work1')
        self.assertFalse(task.completed)

        # Check task appears in list view
        list_response = self.client.get(reverse('task_list'))
        self.assertContains(list_response, 'Mohit Work1')
        self.assertContains(list_response, 'Test Work1')
        self.assertNotContains(list_response, "No tasks yet.")

    def test_edit_task(self):
        """Test editing an existing task."""
        task = Task.objects.create(title='Initial Title', description='Initial Desc')
        
        # GET edit page
        response = self.client.get(reverse('edit_task', args=[task.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Edit Task")
        self.assertContains(response, 'Initial Title')

        # POST edit
        update_data = {
            'title': 'Updated Title',
            'description': 'Updated Desc',
            'completed': True
        }
        response = self.client.post(reverse('edit_task', args=[task.id]), data=update_data)
        self.assertRedirects(response, reverse('task_list'))

        task.refresh_from_db()
        self.assertEqual(task.title, 'Updated Title')
        self.assertEqual(task.description, 'Updated Desc')
        self.assertTrue(task.completed)

    def test_toggle_task_completion(self):
        """Test toggling task between completed and pending."""
        task = Task.objects.create(title='Toggle Test', description='Testing toggle', completed=False)
        
        # Toggle to completed
        response = self.client.post(reverse('toggle_task', args=[task.id]))
        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertTrue(task.completed)

        # Toggle back to pending
        response = self.client.post(reverse('toggle_task', args=[task.id]))
        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertFalse(task.completed)

    def test_delete_task(self):
        """Test deleting a task."""
        task = Task.objects.create(title='Delete Me', description='To be removed')
        self.assertEqual(Task.objects.count(), 1)

        response = self.client.post(reverse('delete_task', args=[task.id]))
        self.assertRedirects(response, reverse('task_list'))
        self.assertEqual(Task.objects.count(), 0)

    def test_visual_distinction_completed_vs_pending(self):
        """Test visual distinction in HTML between completed and pending tasks."""
        pending_task = Task.objects.create(title='Pending Task', description='Wait for it', completed=False)
        completed_task = Task.objects.create(title='Finished Task', description='Done with it', completed=True)

        response = self.client.get(reverse('task_list'))
        self.assertContains(response, 'task-row-pending')
        self.assertContains(response, 'task-row-completed')
        self.assertContains(response, 'status-done')
        self.assertContains(response, 'status-pending')
