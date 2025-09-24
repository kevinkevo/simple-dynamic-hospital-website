from django.shortcuts import render
from .models import SiteConfig, MenuItem, Slider, Testimonial, UsefulLink

def home(request):
    site_config = SiteConfig.objects.first()  # Get first config
    menu_items = MenuItem.objects.all().order_by('order')
    sliders = Slider.objects.filter(is_active=True).order_by('position')
    testimonials = Testimonial.objects.all()  # Fetch all testimonials
    useful_links = UsefulLink.objects.all()   # Fetch all useful links
    return render(request, 'home.html', {
        'site_config': site_config,
        'menu_items': menu_items,
        'sliders': sliders,
        'testimonials': testimonials,
        'useful_links': useful_links
    })

def testimonials(request):
    testimonials = Testimonial.objects.all()
    return render(request, 'testimonials.html', {'testimonials': testimonials})

def useful_links(request):
    useful_links = UsefulLink.objects.all()
    return render(request, 'useful_links.html', {'useful_links': useful_links})