from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .models import NewsletterSubscriber, Product


def home(request):
    products = Product.objects.filter(is_featured=True)[:3]
    return render(request, 'store/home.html', {'products': products})


def about(request):
    return render(request, 'store/about.html')


def shop(request):
    products = Product.objects.filter(is_active=True)
    return render(request, 'store/shop.html', {'products': products})


@require_POST
def newsletter_signup(request):
    email = request.POST.get('email', '').strip()
    if email:
        NewsletterSubscriber.objects.get_or_create(email=email)
    return redirect('store:home')
