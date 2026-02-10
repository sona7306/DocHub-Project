from django.urls import path

from DOC_APP import views

urlpatterns = [
    path("index",views.index,name="index"),
    path("admin",views.admin,name="admin"),
    path("doctor",views.doctor,name="doctor"),
    path("patient",views.patient,name="patient"),
    path("login_view",views.login_view,name="login_view"),



]