from django.db import models


class Post(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    description = models.CharField('Краткое описание', max_length=350, blank=True)
    content = models.TextField('Содержание')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    class Meta:
        verbose_name = 'Пост'
        verbose_name_plural = 'Посты'

    def __str__(self):
        return self.title
