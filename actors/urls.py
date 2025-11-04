from django.urls import path
from . import views


urlpatterns = [
    path('actors/', views.ActorListCreateView.as_view(), name='actors_list_create'),
    path('actors/<int:pk>', views.ActorRetrieveUpdateDestroyView.as_view(), name='actors_detail_view'),
]
