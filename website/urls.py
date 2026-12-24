from django.urls import path

from .views import AboutView, HomeView, PortfolioView, ProductsView, WorksView

app_name = 'website'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('about-us/', AboutView.as_view(), name='about'),
    path('portfolio/', PortfolioView.as_view(), name='portfolio'),
    path('products/', ProductsView.as_view(), name='products'),
    path('our-works/', WorksView.as_view(), name='works'),
]
