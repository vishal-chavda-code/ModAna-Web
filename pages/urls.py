from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("tab-1/", views.tab1, name="tab1"),
    path("tab-2/", views.tab2, name="tab2"),
    path("tab-3/", views.tab3, name="tab3"),
    path("tools/", views.tools, name="tools"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("contact/thanks/", views.contact_success, name="contact_success"),
]
