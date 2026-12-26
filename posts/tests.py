from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Post


User = get_user_model()
POST_DATA = {
    'title': 'Заголовок новой статьи',
    'description': 'Описание тестовой статьи',
    'content': 'Содержание тестовой статьи.',
}


def create_post(author, **fields):
    data = POST_DATA | fields
    return Post.objects.create(author=author, **data)


class PostModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user(username='Author')
        cls.other_author = User.objects.create_user(username='Other')
        cls.post = create_post(cls.author)
        cls.other_post = create_post(
            cls.other_author,
            title='Статья другого автора',
        )

    def test_string_representation(self):
        self.assertEqual(str(self.post), POST_DATA['title'])

    def test_authors_of_posts(self):
        self.assertEqual(self.post.author, self.author)
        self.assertEqual(self.other_post.author, self.other_author)

    def test_list_of_posts(self):
        response = self.client.get(reverse('posts:index'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'posts/index.html')

    def test_mine_shows_only_own_posts(self):
        self.client.force_login(self.author)
        response = self.client.get(reverse('posts:mine'))

        posts = response.context['object_list']

        self.assertIn(self.post, posts)
        self.assertNotIn(self.other_post, posts)

    def test_create_post(self):
        self.client.force_login(self.author)
        data = POST_DATA | {'title': 'Тестовая статья'}
        amount_before = Post.objects.count()

        response = self.client.post(reverse('posts:create'), data)

        post = Post.objects.get(title=data['title'])
        self.assertEqual(Post.objects.count(), amount_before + 1)
        self.assertRedirects(response, reverse('posts:index'))
        self.assertEqual(post.author, self.author)

    def test_edit_post(self):
        self.client.force_login(self.post.author)
        new_data = POST_DATA | {'title': 'Изменённый заголовок статьи'}

        response = self.client.post(
            reverse('posts:edit', kwargs={'post_id': self.post.pk}), new_data)

        self.assertRedirects(response, reverse('posts:index'))
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, new_data['title'])

    def test_delete_post(self):
        self.client.force_login(self.post.author)
        response = self.client.post(
            reverse('posts:delete', kwargs={'post_id': self.post.pk})
        )

        self.assertRedirects(response, reverse('posts:index'))
        self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())

    def test_delete_only_own_post(self):
        self.client.force_login(self.other_author)
        response = self.client.post(
            reverse('posts:delete', kwargs={'post_id': self.post.pk})
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(Post.objects.filter(pk=self.post.pk).exists())
