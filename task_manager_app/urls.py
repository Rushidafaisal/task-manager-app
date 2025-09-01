from django.urls import path
from . import views

urlpatterns = [
    # path('login/',views.login,name='login'),
    # path('signup/',views.signup,name='signup'),
    # path('logout/',views.logout,name='logout'),
    path('add/',views.addtask,name='addtask'),
    path('list/',views.tasklist,name='tasklist'),
    path('edit/<int:id>',views.edit,name='edit'),
    path('delete/<int:id>',views.delete,name='delete'),
    path('dashboard/',views.dashboard,name='dashboard')


   
]
