from django.shortcuts import render

from first_app.models import Shop


# Create your views here.
def index(request):
    dic = {
        'title': 'Home',
    }
    return render(request, "index.html", context=dic)

# Cần thêm hàm này:
def about(request):
    dic = {
        'title': 'About Us',
        # Thêm các dữ liệu cần thiết khác nếu có
    }
    # Đảm bảo bạn có file 'about.html' trong thư mục templates/
    return render(request, "about.html", context=dic)

def shop(request):
    accShop = Shop.objects.all()
    dic = {
        'accShop': accShop,
        'title': 'Shop'
    }
    return render(request, "shop.html", context=dic)


def services(request):
    dic = {
        'title': 'Services',
    }
    # Đảm bảo bạn có file services.html trong thư mục templates/
    return render(request, "services.html", context=dic)


# Hàm view cho trang Contact
def contact(request):
    dic = {
        'title': 'Contact Us',
    }
    # Đảm bảo bạn có file contact.html trong thư mục templates/
    return render(request, "contact.html", context=dic)

def cart(request):
    return render(request, "cart.html")