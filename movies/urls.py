from django.urls import path
from . import views


urlpatterns = [
    path('movies/', views.MovieListCreateView.as_view(), name='movies_list_create'),
    path('movies/<int:pk>', views.MovieRetrieveUpdateDestroyView.as_view(), name='movies_detail_view'),
    path('movies/stats/', views.MovieStatsView.as_view(), name='movie_stats_view'),
]
