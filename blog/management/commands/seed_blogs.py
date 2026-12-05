import random
import uuid
from io import BytesIO

from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils.text import slugify
from faker import Faker
from PIL import Image, ImageDraw

from blog.models import Blog, Category

fake = Faker()


class Command(BaseCommand):
    help = "Generate fake blog posts using Faker"

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=25,
            help="Number of blog posts to generate (default: 25)",
        )

    def handle(self, *args, **options):
        count = options["count"]

        if count < 1:
            raise CommandError("Count must be greater than zero.")

        User = get_user_model()

        users = list(User.objects.all())
        categories = list(Category.objects.all())

        if not users:
            raise CommandError("Create at least one user first.")

        if not categories:
            raise CommandError("Create at least one category first.")

        status_choices = list(Blog._meta.get_field("status").choices)

        if not status_choices:
            raise CommandError("Blog status choices are missing.")

        self.stdout.write("Generating blog posts...")

        with transaction.atomic():
            for i in range(count):
                title = fake.sentence(nb_words=7).rstrip(".")

                blog = Blog(
                    title=title,
                    slug=self.generate_slug(title),
                    category=random.choice(categories),
                    author=random.choice(users),
                    short_description=fake.paragraph(nb_sentences=3),
                    blog_body=self.generate_html(),
                    status=random.choice(status_choices)[0],
                    is_featured=random.random() < 0.15,
                )

                blog.featured_image.save(
                    f"seed-blog-{uuid.uuid4().hex[:12]}.jpg",
                    self.generate_image(title),
                    save=False,
                )

                blog.save()

                self.stdout.write(self.style.SUCCESS(f"{i + 1}. Created: {blog.title}"))

        self.stdout.write(
            self.style.SUCCESS(f"\nSuccessfully generated {count} blog posts!")
        )

    @staticmethod
    def generate_slug(title):
        base_slug = slugify(title) or "blog-post"
        slug = base_slug
        counter = 1

        while Blog.objects.filter(slug=slug).exists():
            slug = f"{base_slug}-{counter}"
            counter += 1

        return slug

    @staticmethod
    def generate_html():
        paragraphs = fake.paragraphs(nb=random.randint(5, 10))

        html = f"<h2>{fake.sentence(nb_words=5)}</h2>"

        for index, paragraph in enumerate(paragraphs):
            html += f"<p>{paragraph}</p>"

            if index == 2:
                html += f"<h3>{fake.sentence(nb_words=4)}</h3>"

        html += f"""
            <h3>Conclusion</h3>
            <p>{fake.paragraph(nb_sentences=5)}</p>
        """

        return html

    @staticmethod
    def generate_image(title):
        """
        Generate a simple placeholder JPEG for ImageField.
        """

        image = Image.new(
            "RGB",
            (1200, 630),
            color=(
                random.randint(40, 180),
                random.randint(40, 180),
                random.randint(40, 180),
            ),
        )

        draw = ImageDraw.Draw(image)

        draw.text(
            (50, 280),
            title[:65],
            fill="white",
        )

        buffer = BytesIO()
        image.save(buffer, format="JPEG", quality=85)

        return ContentFile(buffer.getvalue())
