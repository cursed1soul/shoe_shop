from django.db import models
from django.conf import settings


# ПУНКТ ВЫДАЧИ
class PunktVydachi(models.Model):

    adres = models.CharField(
        max_length=255,
        verbose_name="Адрес"
    )

    def __str__(self):
        return self.adres

    class Meta:
        verbose_name = "Пункт выдачи"
        verbose_name_plural = "Пункты выдачи"


# ТОВАР
class Tovar(models.Model):

    naz = models.CharField(
        max_length=200,
        verbose_name="Название"
    )

    cena = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Цена"
    )

    skidka = models.IntegerField(
        default=0,
        verbose_name="Скидка"
    )

    foto = models.ImageField(
        upload_to="tovary/",
        blank=True
    )

    punkt = models.ForeignKey(
        PunktVydachi,
        on_delete=models.CASCADE,
        verbose_name="Пункт выдачи"
    )

    @property
    def cena_so_skidkoi(self):
        return self.cena * (1 - self.skidka / 100)

    def __str__(self):
        return self.naz

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"


# ЗАКАЗ
class Zakaz(models.Model):

    STATUS_CHOICES = [
        ("new", "Новый"),
        ("done", "Выполнен"),
        ("cancel", "Отменён"),
    ]

    tovar = models.ForeignKey(
        Tovar,
        on_delete=models.CASCADE
    )

    klient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    data = models.DateField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new"
    )

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"