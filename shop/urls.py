from django.urls import path

from . import views


urlpatterns = [

    # главная
    path(
        '',
        views.index,
        name='index'
    ),

    # вход
    path(
        'login/',
        views.login_view,
        name='login'
    ),

    # выход
    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    # товары
    path(
        'tovary/',
        views.tovar_list,
        name='tovar_list'
    ),

    # добавить товар
    path(
        'tovary/add/',
        views.tovar_add,
        name='tovar_add'
    ),

    # редактировать
    path(
        'tovary/edit/<int:pk>/',
        views.tovar_edit,
        name='tovar_edit'
    ),

    # удалить
    path(
        'tovary/delete/<int:pk>/',
        views.tovar_del,
        name='tovar_del'
    ),

    # список заказов
    path(
        'zakazy/',
        views.zakaz_list,
        name='zakaz_list'
    ),

]