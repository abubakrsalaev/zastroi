from django.contrib import admin

from .models import Lead, Project


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'phone', 'message')
    readonly_fields = ('created_at',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'sort_order', 'is_published', 'is_featured')
    list_filter = ('status', 'is_published', 'is_featured')
    search_fields = ('name', 'description')
    list_editable = ('sort_order', 'is_published', 'is_featured')
