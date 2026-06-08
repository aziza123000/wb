from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(18), MaxValueValidator(65)],
        null=True, blank=True
    )
    phone_num = PhoneNumberField(null=True, blank=True)
    avatar = models.ImageField(upload_to='user_image/', null=True, blank=True)


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Product(models.Model):
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    art_num = models.PositiveIntegerField(unique=True, verbose_name='АРТИКУЛ')
    description = models.TextField()
    product_type = models.BooleanField()
    video = models.FileField(upload_to='product_videos')
    create_date = models.DateField(auto_now_add=True)
    title = models.CharField(verbose_name="Title", max_length=50)
    stock = models.PositiveSmallIntegerField()
    image = models.ImageField()

    def __str__(self):
        return self.product_name


