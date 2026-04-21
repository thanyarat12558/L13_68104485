from django.urls import path
from myapp import views
urlpatterns = [
    path('',views.index),
    path('about',views.about),
    path('form',views.form),
    path('addData', views.addData),
    path('delete/<person_id>', views.deleteData),
    path('edit/<person_id>', views.editPage),
    path('update/<person_id>', views.updateData),
]