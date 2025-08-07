from django.db import models
from django.contrib.auth.models import User

from django.utils.text import slugify

class University(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, blank=True, null=True)
    city = models.CharField(max_length=100)
    is_public = models.BooleanField(default=True, help_text="Public university if true; private if false")
    description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='university_logos/', blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Program(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    degree_level = models.CharField(max_length=50) # Bachelor's, Master's, PhD
    language = models.CharField(max_length=50) # English, Italian
    field_of_study = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} at {self.university.name}"

class Scholarship(models.Model):
    SCHOLARSHIP_TYPES = [
        ('GOVT', 'Government Funded'),
        ('UNI', 'University Funded'),
        ('PRIVATE', 'Private/Corporate'),
        ('RESEARCH', 'Research Grant'),
        ('SPORTS', 'Sports Scholarship'),
        ('MERIT', 'Merit-based'),
        ('NEED', 'Need-based'),
    ]
    
    name = models.CharField(max_length=200)
    provider = models.CharField(max_length=200)
    description = models.TextField()
    eligibility = models.TextField()
    scholarship_type = models.CharField(
        max_length=20,
        choices=SCHOLARSHIP_TYPES,
        default='MERIT',
        help_text="Type of scholarship"
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, help_text="Scholarship amount if fixed")
    deadline = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    saved_programs = models.ManyToManyField(Program, blank=True)
    saved_scholarships = models.ManyToManyField(Scholarship, blank=True)

    def __str__(self):
        return self.user.username

class Country(models.Model):
    code = models.CharField(max_length=2, primary_key=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "countries"
