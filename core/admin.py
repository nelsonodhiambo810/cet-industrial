from django.contrib import admin
from .models import Service, Product, Project, ContactInquiry

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_featured']
    list_editable = ['order', 'is_featured']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'category', 'part_number', 'in_stock']
    list_filter = ['brand', 'category', 'in_stock']
    search_fields = ['name', 'part_number']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'client', 'year', 'is_featured']
    list_filter = ['year', 'is_featured']

@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'company', 'email', 'subject', 'created_at', 'is_read']
    list_filter = ['is_read', 'created_at']
    readonly_fields = ['created_at']
