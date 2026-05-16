from django.contrib import admin

from .models import Tovar
from .models import PunktVydachi
from .models import Zakaz


# ПУНКТЫ ВЫДАЧИ
@admin.register(PunktVydachi)
class PunktVydachiAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "adres",
    )

    search_fields = (
        "adres",
    )


# ТОВАРЫ
@admin.register(Tovar)
class TovarAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "naz",
        "cena",
        "skidka",
        "punkt",
    )

    list_filter = (
        "punkt",
        "skidka",
    )

    search_fields = (
        "naz",
    )

    list_editable = (
        "cena",
        "skidka",
    )


# ЗАКАЗЫ
@admin.register(Zakaz)
class ZakazAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "tovar",
        "klient",
        "data",
        "status",
    )

    list_filter = (
        "status",
        "data",
    )

    search_fields = (
        "klient__username",
        "tovar__naz",
    )

    list_editable = (
        "status",
    )