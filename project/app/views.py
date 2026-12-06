from django.shortcuts import render


def index(request):
    """Render the simple JavaScript calculator page."""
    return render(request, 'index.html')

