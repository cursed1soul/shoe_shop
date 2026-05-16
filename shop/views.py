from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout

from .models import Tovar
from .models import Zakaz

from .forms import TovarForm


# ГЛАВНАЯ
def index(request):
    return redirect("tovar_list")


# ВХОД
def login_view(request):

    error = ""

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect("tovar_list")

        error = "Неверный логин или пароль"

    return render(
        request,
        "shop/login.html",
        {
            "error": error
        }
    )


# ВЫХОД
def logout_view(request):
    logout(request)
    return redirect("login")


# СПИСОК ТОВАРОВ
def tovar_list(request):

    tovary = Tovar.objects.select_related("punkt").all()

    # фильтры только менеджеру и админу
    if request.user.is_staff or request.user.is_superuser:

        q = request.GET.get("q")

        if q:
            tovary = tovary.filter(
                naz__icontains=q
            )

        sort = request.GET.get("sort")

        if sort:
            tovary = tovary.order_by(sort)

    return render(
        request,
        "shop/tovar_list.html",
        {
            "tovary": tovary
        }
    )


# ДОБАВЛЕНИЕ ТОВАРА
def tovar_add(request):

    if not request.user.is_superuser:
        return redirect("tovar_list")

    form = TovarForm(
        request.POST or None,
        request.FILES or None
    )

    if form.is_valid():
        form.save()
        return redirect("tovar_list")

    return render(
        request,
        "shop/tovar_form.html",
        {
            "form": form
        }
    )


# РЕДАКТИРОВАНИЕ
def tovar_edit(request, pk):

    if not request.user.is_superuser:
        return redirect("tovar_list")

    tovar = get_object_or_404(
        Tovar,
        pk=pk
    )

    form = TovarForm(
        request.POST or None,
        request.FILES or None,
        instance=tovar
    )

    if form.is_valid():
        form.save()
        return redirect("tovar_list")

    return render(
        request,
        "shop/tovar_form.html",
        {
            "form": form
        }
    )


# УДАЛЕНИЕ
def tovar_del(request, pk):

    if not request.user.is_superuser:
        return redirect("tovar_list")

    tovar = get_object_or_404(
        Tovar,
        pk=pk
    )

    if request.method == "POST":
        tovar.delete()
        return redirect("tovar_list")

    return render(
        request,
        "shop/tovar_confirm_delete.html",
        {
            "tovar": tovar
        }
    )


# СПИСОК ЗАКАЗОВ
def zakaz_list(request):

    if not (
        request.user.is_staff
        or request.user.is_superuser
    ):
        return redirect("tovar_list")

    zakazy = Zakaz.objects.select_related(
        "tovar",
        "klient"
    ).all()

    return render(
        request,
        "shop/zakaz_list.html",
        {
            "zakazy": zakazy
        }
    )