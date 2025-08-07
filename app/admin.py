from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import University, Program, Scholarship, StudentProfile


class ProgramInline(admin.TabularInline):
    model = Program
    extra = 0


@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["name", "slug", "city"]}),
        (
            "Additional information",
            {"fields": ["is_public", "description", "logo"], "classes": ["collapse"]},
        ),
    ]
    inlines = [ProgramInline]
    list_display = ("name", "city", "is_public")
    list_filter = ("is_public",)
    search_fields = ("name", "city")


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ("name", "university", "degree_level", "language", "field_of_study")
    list_filter = ("degree_level", "language", "field_of_study")
    search_fields = ("name", "university__name")


@admin.register(Scholarship)
class ScholarshipAdmin(admin.ModelAdmin):
    list_display = ("name", "provider")
    search_fields = ("name", "provider")


class StudentProfileInline(admin.StackedInline):
    model = StudentProfile
    can_delete = False
    verbose_name_plural = "Student Profile"


class UserAdmin(BaseUserAdmin):
    inlines = (StudentProfileInline,)
    list_display = ("username", "email", "first_name", "last_name", "is_staff", "date_joined")
    list_filter = ("is_staff", "is_superuser", "is_active")


# Re-register User with the extended admin
admin.site.unregister(User)
admin.site.register(User, UserAdmin)

# Site branding
admin.site.site_header = "Study in Italy Administration"
admin.site.site_title = "Study in Italy Admin"
admin.site.index_title = "Dashboard"
