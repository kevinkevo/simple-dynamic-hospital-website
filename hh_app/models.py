from django.db import models

class SiteConfig(models.Model):
    logo = models.ImageField(upload_to='logos/', null=True, blank=True)
    title = models.CharField(max_length=100, default="HH INTEGRATED HEALTHCARE")
    tagline = models.CharField(max_length=200, default="WITHOUT SURGERY WE TREAT CHRONIC PAINS")
    nairobi_phone = models.CharField(max_length=20, default="+254 (0) 705700777")
    mombasa_phone = models.CharField(max_length=20, default="+254 (0) 784700700")
    cta_text = models.CharField(max_length=50, default="Appointments & Referrals")

    def __str__(self):
        return self.title

class MenuItem(models.Model):
    title = models.CharField(max_length=50)
    url = models.CharField(max_length=100, default="/")
    order = models.PositiveIntegerField(default=0, help_text="Order of appearance in menu")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

class Slider(models.Model):
    # Content Elements
    title = models.CharField(max_length=255, blank=True, help_text="Main heading for the slider.")
    subtitle = models.CharField(max_length=255, blank=True, help_text="Smaller subtitle below the title.")
    paragraph = models.TextField(blank=True, help_text="Descriptive text or body content.")
    descriptive = models.TextField(blank=True, default="", help_text="Descriptive")
    highlight_text = models.CharField(max_length=255, blank=True, help_text="Emphasized text, e.g., bolded section.")
    list_items = models.TextField(blank=True, help_text="Semicolon-separated list items (e.g., 'Item 1; Item 2')")

    # Quote Section
    quote = models.TextField(blank=True, help_text="Main quote for testimonial-style sliders.")
    secondary_quote = models.TextField(blank=True, help_text="Supporting quote text.")
    author = models.CharField(max_length=255, blank=True, help_text="Author or source of the quote.")

    # Visual Design
    image = models.ImageField(upload_to='slider_images/', help_text="Background image for the slider.")
    overlay_position = models.CharField(
        max_length=10,
        choices=[('top-left', 'Top Left'), ('right', 'Right')],
        default='right',
        help_text="Position of the overlay box on the image."
    )
    overlay_bg_color = models.CharField(
        max_length=30,
        default='transparent',
        help_text="Background color of the overlay (e.g., #000000 or rgba(0,0,0,0.5))"
    )
    overlay_opacity = models.FloatField(default=1.0, help_text="Opacity for the overlay (0.0 - 1.0)")
    text_color = models.CharField(max_length=7, default='#002c5f', help_text="Text color in hex format (e.g., #FFFFFF)")
    link_text_color = models.CharField(max_length=7, default='#ff0000', help_text="Link text color in hex format (e.g., #ff0000)")

    # Call-to-Action
    link_text = models.CharField(max_length=255, blank=True, help_text="Button or link text (e.g., Read More)")
    link_url = models.URLField(max_length=500, blank=True, help_text="Destination URL for the link")

    # Control
    position = models.PositiveIntegerField(default=0, help_text="Display order. Lower numbers appear first.")
    is_active = models.BooleanField(default=True, help_text="Only active sliders will be shown")

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # List parser helper
    def get_list_items(self):
        if self.list_items:
            return [item.strip() for item in self.list_items.split(';') if item.strip()]
        return []

    def __str__(self):
        return self.title or self.quote or f"Slider #{self.pk}"

    class Meta:
        ordering = ['position', '-created_at']

class Page(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    slug = models.SlugField(unique=True, help_text="Used for URL, e.g., 'home'")
    is_active = models.BooleanField(default=True, help_text="Uncheck to hide page")

    def __str__(self):
        return self.title
    

# Testimonials Model
class Testimonial(models.Model):
    video = models.FileField(upload_to='testimonials/videos/', blank=True, null=True, help_text="Upload video file (e.g., .mp4)")
    quote = models.TextField(blank=True, null=True)
    author = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='testimonials/photos/', blank=True, null=True)
    rating = models.PositiveSmallIntegerField(default=0, choices=[(i, '★' * i) for i in range(1, 6)], blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author}'s Testimonial"

# Useful Links Model
class UsefulLink(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='useful_links/', blank=True, null=True)
    url = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

from django.db import models

class FooterSection(models.Model):
    # 1. Brand Info
    company_name = models.CharField(max_length=100, help_text="Company Name (styled in the header font).", default="")
    logo = models.ImageField(upload_to="footer/logos/", blank=True, null=True)
    about = models.TextField(help_text="Short about text for the company.", blank=True, default="")

    # 2. Services (one service per line)
    services = models.TextField(
        help_text=("List services (one per line). Example:\n"
                   "Chronic Illnesses\nAcupuncture Center\nFertility Fundamental\nMental Health"),
        blank=True,
        default=""
    )

    # 3. Opening Hours
    opening_hours = models.TextField(
        help_text=("Days and hours of operation (Example: Mon–Fri: 9am–5pm, Sat–Sun: 10am–4pm). "
                   "You can also use '24 hrs'."),
        blank=True,
        default=""
    )

    # 4. Contact Info
    nairobi_phone_1 = models.CharField(max_length=30, help_text="Enter first Nairobi phone number (with country code).", blank=True, default="")
    nairobi_phone_2 = models.CharField(max_length=30, help_text="Enter second Nairobi phone number (with country code).", blank=True, default="")
    mombasa_phone = models.CharField(max_length=30, help_text="Enter Mombasa phone number (with country code).", blank=True, default="")
    email = models.EmailField(blank=True, default="")
    address = models.TextField(help_text="Enter the full physical address.", blank=True, default="")
    website = models.URLField(max_length=200, help_text="Enter the website URL (e.g., www.hhinternational.com).", blank=True, default="")

    # 5. New Sections
    hh_training_center_items = models.TextField(
        help_text=("List HH Training Center items (one per line). Example:\n"
                   "Job Vacancy\nJob Training/Internship\nMedical Students"),
        blank=True,
        default=""
    )
    about_items = models.TextField(
        help_text=("List About items (one per line). Example:\n"
                   "Our History\nMission & Vision\nGlobal Partnership\nMembership"),
        blank=True,
        default=""
    )
    hh_healthcare_academy_items = models.TextField(
        help_text=("List HH Healthcare Academy items (one per line). Example:\n"
                   "Gallery\nTestimonials"),
        blank=True,
        default=""
    )

    # 6. Copyright
    copyright_notice = models.CharField(
        max_length=255,
        help_text="Example: © 2025 Company Name. All rights reserved.",
        blank=True,
        default=""
    )

    class Meta:
        verbose_name = "Footer"
        verbose_name_plural = "Footer"

    def __str__(self):
        return f"Footer - {self.company_name}"

    def get_services_as_list(self):
        """ Returns services as a list for easy iteration in templates """
        return [line.strip() for line in self.services.splitlines() if line.strip()]

    def get_hh_training_center_items(self):
        """ Returns HH Training Center items as a list """
        return [line.strip() for line in self.hh_training_center_items.splitlines() if line.strip()]

    def get_about_items(self):
        """ Returns About items as a list """
        return [line.strip() for line in self.about_items.splitlines() if line.strip()]

    def get_hh_healthcare_academy_items(self):
        """ Returns HH Healthcare Academy items as a list """
        return [line.strip() for line in self.hh_healthcare_academy_items.splitlines() if line.strip()]