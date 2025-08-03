from django.urls import path


from ManeeshaApp2 import views

urlpatterns = [
    path('third/', views.f3),
    path('fourth/', views.f4),
]