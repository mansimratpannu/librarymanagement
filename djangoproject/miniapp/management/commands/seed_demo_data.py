from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.db import transaction

from miniapp.models import Book, BookCopy, Student


BOOKS = [
    {
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "isbn": "9780743273565",
        "pages": 180,
        "category": "Classic Fiction",
        "shelf_location": "A-01",
        "summary": "A classic novel set among the wealthy communities of the Jazz Age.",
        "copies": 2,
    },
    {
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "isbn": "9780061120084",
        "pages": 336,
        "category": "Classic Fiction",
        "shelf_location": "A-02",
        "summary": "A story of justice and childhood in a small Southern town.",
        "copies": 2,
    },
    {
        "title": "1984",
        "author": "George Orwell",
        "isbn": "9780451524935",
        "pages": 328,
        "category": "Science Fiction",
        "shelf_location": "B-01",
        "summary": "A dystopian novel about surveillance and control.",
        "copies": 2,
    },
    {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "isbn": "9780141439518",
        "pages": 432,
        "category": "Classic Fiction",
        "shelf_location": "A-03",
        "summary": "A witty novel about family, first impressions, and relationships.",
        "copies": 2,
    },
    {
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "isbn": "9780547928227",
        "pages": 310,
        "category": "Fantasy",
        "shelf_location": "B-02",
        "summary": "Bilbo Baggins joins a quest across Middle-earth.",
        "copies": 2,
    },
    {
        "title": "Educated",
        "author": "Tara Westover",
        "isbn": "9780399590504",
        "pages": 352,
        "category": "Memoir",
        "shelf_location": "C-01",
        "summary": "A memoir about learning, family, and building a new life.",
        "copies": 2,
    },
    {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "isbn": "9780062315007",
        "pages": 208,
        "category": "Fiction",
        "shelf_location": "C-02",
        "summary": "A young shepherd travels in search of a distant treasure.",
        "copies": 2,
    },
    {
        "title": "Atomic Habits",
        "author": "James Clear",
        "isbn": "9780735211292",
        "pages": 320,
        "category": "Personal Development",
        "shelf_location": "D-01",
        "summary": "A practical guide to building useful habits through small changes.",
        "copies": 2,
    },
]

STUDENTS = [
    ("demo_reader_01", "Demo Reader One", "DEMO-2026-001"),
    ("demo_reader_02", "Demo Reader Two", "DEMO-2026-002"),
    ("demo_reader_03", "Demo Reader Three", "DEMO-2026-003"),
]


class Command(BaseCommand):
    help = "Create a small, fictional starter catalog and student list. Safe to rerun."

    @transaction.atomic
    def handle(self, *args, **options):
        for entry in BOOKS:
            book_data = {key: value for key, value in entry.items() if key != "copies"}
            book, _ = Book.objects.get_or_create(
                isbn=entry["isbn"], defaults=book_data
            )
            for copy_number in range(1, entry["copies"] + 1):
                BookCopy.objects.get_or_create(book=book, copy_number=copy_number)

        for username, full_name, student_id in STUDENTS:
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    "first_name": full_name.split()[0],
                    "last_name": " ".join(full_name.split()[1:]),
                    "email": f"{username}@example.invalid",
                },
            )
            if created:
                user.set_unusable_password()
                user.save(update_fields=["password"])
            Student.objects.get_or_create(
                user=user,
                defaults={"student_id": student_id, "full_name": full_name},
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Starter data ready: {Book.objects.count()} books, "
                f"{BookCopy.objects.count()} copies, {Student.objects.count()} students."
            )
        )
