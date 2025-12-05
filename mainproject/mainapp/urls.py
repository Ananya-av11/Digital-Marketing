from django.urls import path
from .import views

urlpatterns = [
    path('',views.index,name='index'),
    path('loginpage',views.loginpage,name='loginpage'),
    path('login_fun',views.login_fun,name='login_fun'),
    path('register',views.register,name='register'),
    path('register_fun',views.register_fun,name='register_fun'),
    path('check_user_exists/', views.check_user_exists, name='check_user_exists'),


    path('admindashboard',views.admindashboard,name='admindashboard'),
    path('admin_approve/<int:pk>',views.admin_approve,name='admin_approve'),
    path('admin_disapprove/<int:pk>',views.admin_disapprove,name='admin_disapprove'),

    path('executivedashboard',views.executivedashboard,name='executivedashboard'),

    path('tldashboard',views.tldashboard,name='tldashboard'),
    path('tl_approve/<int:pk>',views.tl_approve,name='tl_approve'),
    path('tl_disapprove/<int:pk>',views.tl_disapprove,name='tl_disapprove'),

    path('clientdashboard',views.clientdashboard,name='clientdashboard'),

    path('logoutfun',views.logoutfun,name='logoutfun')

]