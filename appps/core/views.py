from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from django.shortcuts import render

class HealthCheckView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({
            'success': True,
            'message': 'API is running',
            'status': 'healthy'
        })




def home(request):
    return render(request, 'store/home.html')


def products_page(request):
    return render(request, 'store/products.html')


def product_detail_page(request, product_id):
    return render(
        request,
        'store/product_detail.html',
        {'product_id': product_id}
    )


def cart_page(request):
    return render(request, 'store/cart.html')


def login_page(request):
    return render(request, 'store/login.html')


def register_page(request):
    return render(request, 'store/register.html')


def profile_page(request):
    return render(request, 'store/profile.html')
