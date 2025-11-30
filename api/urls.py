from django.urls import path

from rest_framework.urlpatterns import format_suffix_patterns

from . import views

urlpatterns = [
    path('items', views.get_items, name='items'),
    path('item/<id>/', views.get_item, name='item'),
    path('item', views.create_item, name='item'),
]

urlpatterns = format_suffix_patterns(urlpatterns)