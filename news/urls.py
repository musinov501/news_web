from django.urls import path
from .views import home, news_by_category, show_in_detail, save_comment, save_news


urlpatterns = [
    path('', home, name='home'),
    path('category/<int:category_id>/', news_by_category, name= 'news_by_category' ),
    path('news/add/', save_news, name= 'add_news'),
    path('news/<int:pk>/', show_in_detail, name = 'news_detail'),
    path('news/comment/add/<int:news_id>/', save_comment, name= 'add_comment')
]
