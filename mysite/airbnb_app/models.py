from django.db import models
from django.contrib.auth.models import AbstractUser
from  django.core.validators import MaxValueValidator,MinValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class Profile(AbstractUser):

    ROLE_CHOICES = (
        ('guest', 'guest'),
        ('host', 'host'),
    )

    role = models.CharField (max_length=10,choices=ROLE_CHOICES,default='guest')
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(15), MaxValueValidator(80)],null=True, blank=True)
    phone_number = PhoneNumberField(region='KG', default='996', null=True, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name},{self.last_name}'

class Amenity(models.Model):
    name = models.CharField(max_length=64)
    icon = models.ImageField (upload_to= 'amenities_icons',  max_length=64, blank=True)

    def __str__(self):
     return self.name

class City(models.Model):
    city_name= models.CharField(max_length=64)

    def __str__(self):
        return self.city_name



class Property(models.Model):
    PROPERTY_TYPE_CHOICES = (
        ('квартира', 'квартира'),
        ('дом', 'дом'),
        ('студия', 'студия')
    )

    RULES_CHOICES = (
        ('Курение запрещено', 'Курение запрещено'),
        ('домашние животные разрешено', 'домашние животные разрешено')
    )

    name = models.CharField(max_length=255)
    description = models.TextField()
    price_per_night = models.PositiveIntegerField()
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    property_type = models.CharField(max_length=64,choices=PROPERTY_TYPE_CHOICES)
    rules = models.CharField(max_length=64,choices=RULES_CHOICES,null=True,blank=True)
    max_guests = models.PositiveSmallIntegerField()
    bedrooms = models.PositiveSmallIntegerField()
    bathrooms = models.PositiveSmallIntegerField()
    owner = models.ForeignKey(Profile,on_delete=models.CASCADE,related_name='properties')
    amenities = models.ManyToManyField(Amenity,related_name='properties',blank=True)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class PropertyImage(models.Model):
    property = models.ForeignKey(Property,on_delete=models.CASCADE,related_name='images')
    image = models.ImageField(upload_to='property_images/')



class Booking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'pending'),
        ('approved', 'approved'),
        ('rejected', 'rejected'),
        ('cancelled', 'cancelled')
    )

    property = models.ForeignKey(Property,on_delete=models.CASCADE,related_name='bookings')
    guest = models.ForeignKey(Profile,on_delete=models.CASCADE,related_name='bookings')
    check_in = models.DateField(null=True,blank=True)
    check_out = models.DateField(null=True,blank=True)
    status = models.CharField( max_length=10,choices=STATUS_CHOICES,default='pending')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.guest.username} - {self.property}'

class Review(models.Model):
    user = models.ForeignKey(Profile,on_delete=models.CASCADE,related_name='reviews')
    property = models.ForeignKey(Property,on_delete=models.CASCADE,related_name='reviews')
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username} - {self.property}'

