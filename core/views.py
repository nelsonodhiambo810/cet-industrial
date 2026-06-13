from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Service, Product, Project
from .forms import ContactForm


def home(request):
    featured_projects = Project.objects.filter(is_featured=True)[:3]
    # why_items rendered inline in template via {% empty %} fallback — no DB model needed for demo
    context = {
        'featured_projects': featured_projects,
    }
    return render(request, 'core/home.html', context)


def about(request):
    return render(request, 'core/about.html')


def services(request):
    all_services = Service.objects.all()
    return render(request, 'core/services.html', {'services': all_services})


def products(request):
    brand_filter = request.GET.get('brand', '')
    category_filter = request.GET.get('category', '')
    products_qs = Product.objects.all()
    if brand_filter:
        products_qs = products_qs.filter(brand=brand_filter)
    if category_filter:
        products_qs = products_qs.filter(category=category_filter)
    context = {
        'products': products_qs,
        'brand_filter': brand_filter,
        'category_filter': category_filter,
        'brand_choices': Product.BRAND_CHOICES,
        'category_choices': Product.CATEGORY_CHOICES,
    }
    return render(request, 'core/products.html', context)


def projects(request):
    all_projects = Project.objects.all()
    return render(request, 'core/projects.html', {'projects': all_projects})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Thank you. Your enquiry has been received — our team will respond within one business day.'
            )
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})
