from django.urls import path
from .views import home, news_by_category, show_in_detail


urlpatterns = [
    path('', home, name='home'),
    path('category/<int:category_id>/', news_by_category, name= 'news_by_category' ),
    path('news/<int:pk>/', show_in_detail, name = 'news_detail')
]
