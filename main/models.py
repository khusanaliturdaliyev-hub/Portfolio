from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    bio = models.TextField()
    hero_image = models.ImageField(upload_to='profile/')
    email = models.EmailField()
    phone = models.CharField(max_length=50)
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.full_name


class SocialLink(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="social_links")
    name = models.CharField(max_length=50)
    url = models.URLField()

    def __str__(self):
        return self.name


class Service(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title


class Stat(models.Model):
    label = models.CharField(max_length=100)
    value = models.CharField(max_length=50)

    def __str__(self):
        return self.label


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/')
    link = models.URLField(blank=True)

    def __str__(self):
        return self.title
