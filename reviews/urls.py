from django.urls import path
from . import views


urlpatterns = [
    path('reviews/', views.ReviewListCreateView.as_view(), name='review_list_create'),
    path('reviews/<int:pk>', views.ReviewRetrieveUpdateDestroyView.as_view(), name='reviews_detail_view'),
]
