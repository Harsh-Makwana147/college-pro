
from django.urls import path
from.import views

urlpatterns = [
    path('',views.home),
    path('signup/', views.show_signup_page, name='signup'),
    path('login/', views.show_login_page, name='login'),
    # path('logout/', views.logout, name='logout'),
    path('nav/',views.nav),
    path('footer/',views.footer),
    path('aboutus/',views.aboutus),
    path('product/',views.product),
    path('viewproduct/',views.viewproduct), 
    path('logout/',views.logout), 
    path('cart/',views.cart), 
    path('adminnav/',views.adminnav), 
    path('addcategory/',views.addcategory), 
    path('address/',views.address), 
# path('remixicone/',views.remixicone),
]
