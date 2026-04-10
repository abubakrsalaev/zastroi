from django.db import models


class Project(models.Model):
    class Status(models.TextChoices):
        SALE = 'sale', 'В продаже'
        BUILD = 'build', 'Строится'
        DONE = 'done', 'Сдан'

    name = models.CharField(max_length=200)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.SALE)
    description = models.TextField()
    image_url = models.URLField(max_length=500)
    stat_1 = models.CharField(max_length=64, blank=True)
    stat_2 = models.CharField(max_length=64, blank=True)
    stat_3 = models.CharField(max_length=64, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['sort_order', 'id']

    def __str__(self):
        return self.name


class Lead(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=40)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} ({self.phone})'
