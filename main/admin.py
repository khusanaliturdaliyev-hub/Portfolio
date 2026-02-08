from django.contrib import admin
from .models import Profile, SocialLink, Service, Stat, Project


class SocialLinkInline(admin.TabularInline):
    model = SocialLink
    extra = 1


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "role", "email", "phone", "location")
    inlines = [SocialLinkInline]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "subtitle")


@admin.register(Stat)
class StatAdmin(admin.ModelAdmin):
    list_display = ("label", "value")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "link")
