from gc import get_objects

from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse

from first_app.models import About, Service


# Create your views here.
def index(request):
    dict = {
        'title': 'Home',
    }
    return render(request, "index.html", context = dict)
def about(request):
    accAbout = About.objects.all()
    dict = {
        'title': "About Us",
        'accAbout': accAbout,
    }
    return render(request, "about.html", context=dict)
def contact(request):
    return render(request, "contact.html")
def kitchen(request):
    return render(request, "product/kitchen.html")
def tv(request):
    return render(request, "product/tv.html")
def laptop(request):
    return render(request, "product/laptop.html")
def service(request):
    accService = Service.objects.all()
    dict = {
        'title': "Service",
        'accService': accService,
    }
    return render(request, "service.html", context=dict)
def team(request):
    return render(request, "team.html")
def portfolio(request):
    return render(request, "portfolio.html")
def blog(request):
    return render(request, "blog.html")
def single(request):
    return render(request, "single.html")
def about_detail(request):
    accAbout = About.objects.all()
    dict = {
        'title': "About Detail",
        'accAbout': accAbout,
    }
    return render(request, "about_detail.html", context=dict)

def service_detail(request, pk):
    # Lấy 1 service cụ thể
    service = get_object_or_404(Service, pk=pk)

    # Lấy toàn bộ service để lặp trong template
    services = Service.objects.all()

    context = {
        'service': service,    # object chi tiết
        'services': services,  # queryset danh sách
    }
    return render(request, "service_detail.html", context)