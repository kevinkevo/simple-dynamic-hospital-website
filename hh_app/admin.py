from django.contrib import admin
from .models import SiteConfig, MenuItem, Slider, Page

@admin.register(SiteConfig)
class SiteConfigAdmin(admin.ModelAdmin):
    list_display = ('title', 'tagline', 'nairobi_phone', 'mombasa_phone', 'cta_text')
    search_fields = ('title', 'tagline')

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'order')
    list_editable = ('order',)
    search_fields = ('title', 'url')

@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ('title', 'overlay_position', 'position', 'is_active', 'created_at')
    list_filter = ('overlay_position', 'is_active')
    search_fields = ('title', 'subtitle', 'paragraph', 'descriptive', 'quote', 'author')
    filter_horizontal = ()

@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'content')

from django.contrib import admin
from .models import Testimonial, UsefulLink, FooterSection

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('author', 'created_at')
    search_fields = ('author', 'quote')

@admin.register(UsefulLink)
class UsefulLinkAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'created_at')
    search_fields = ('title', 'url')


from django.contrib import admin
from .models import FooterSection

@admin.register(FooterSection)
class FooterSectionAdmin(admin.ModelAdmin):
    list_display = ("company_name", "nairobi_phone_1", "nairobi_phone_2", "mombasa_phone", "email", "website")  # Updated list
    search_fields = ("company_name", "email", "nairobi_phone_1", "nairobi_phone_2", "mombasa_phone", "website")  # Updated search
    fieldsets = (
        ("Brand Information", {
            "fields": ("company_name", "logo", "about"),
        }),
        ("Services", {
            "fields": ("services",),
        }),
        ("Opening Hours", {
            "fields": ("opening_hours",),
        }),
        ("Contact Details", {
            "fields": ("nairobi_phone_1", "nairobi_phone_2", "mombasa_phone", "email", "address", "website"),  # Updated fields
        }),
        ("New Sections", {
            "fields": ("hh_training_center_items", "about_items", "hh_healthcare_academy_items"),
        }),
        ("Footer Text", {
            "fields": ("copyright_notice",),
        }),
    )