import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog.settings')
django.setup()

from django_seed import Seed
from django.utils import timezone
from posts.models import Post


def seed_posts(number: int = 10) -> None:
    seeder: Seed = Seed.seeder()

    seeder.add_entity(Post, number, {
        'title': lambda x: seeder.faker.sentence(nb_words=5),
        'description': lambda x: seeder.faker.sentence(nb_words=15),
        'content': lambda x: '\n'.join(seeder.faker.paragraphs(nb=5)),
        'created_at': lambda x: timezone.now()
    })

    seeder.execute()


if __name__ == '__main__':
    seed_posts(30)
