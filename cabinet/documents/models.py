from django.db import models
from django.conf import settings
from pgvector.django import VectorField

# Create your models here.
class Business(models.Model):
    name = models.CharField(max_length=225)
    date_time = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Document(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    file = models.FileField(upload_to="documents/%Y/%m/%d")
    original_name = models.CharField(max_length=225)
    extracted_text = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)


    class Status(models.TextChoices):
        UPLOADED = 'uploaded', 'Завантажено'
        EXTRACTED = 'extracted', 'Текст витягнуто'
        INDEXED = 'indexed', 'Індексовано'
        ERROR = 'error', 'Помилка'

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.UPLOADED)

    def __str__(self):
        return self.original_name


class Chunk(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name="chunks")
    item_chunk = models.PositiveIntegerField()
    text_chunk = models.TextField()
    vector = VectorField(dimensions=1536)


    class Meta:
        ordering = ['item_chunk']


    def __str__(self):
        return (f'Файл: {self.document.original_name}; Фрагмент: {self.item_chunk}')