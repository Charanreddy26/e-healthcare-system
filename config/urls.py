from django.urls import path
from dashboard.views import overview, reset
urlpatterns = [path('', overview, name='overview'), path('reset/', reset, name='reset')]
