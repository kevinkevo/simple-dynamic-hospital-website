from .models import FooterSection

def footer_context(request):
    footer = FooterSection.objects.first()  # Get the first FooterSection instance
    return {'footer': footer}