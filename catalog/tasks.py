from celery import shared_task
from .models import Book
import time

@shared_task
def count_books():
    time.sleep(1)
    count = Book.objects.count()
    print(f'Total books in the database: {count}')
    return count