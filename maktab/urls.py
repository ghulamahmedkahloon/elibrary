# Bismillahirahmanirahim
from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name="home"),
    path('register',views.Registers,name='register'),
    path('login',views.Login,name='login'),
    path('explore',views.explore, name = 'explore'),
    path('addbook/<int:user_id>/',views.addBook,name = 'addBook'),
    path('contri/<int:user_id>',views.contri,name = 'contri'),
    path('logout',views.logout,name='logout'),
    path('deleteBook/<int:book_id>',views.delete_book , name = 'delete_book'),
    path('edit_book/<int:book_id>', views.edit_book, name = 'edit_book'),
    path('viewBook/<int:book_id>', views.viewBook , name= 'viewBook')
]