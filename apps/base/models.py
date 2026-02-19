from django.db import models

class MyBaseInfo(models.Model):
    first_name = models.CharField("Имя", max_length=100)
    last_name = models.CharField("Фамилия", max_length=100)
    descriptions = models.TextField("Описание")
    image = models.ImageField("Фото", upload_to="base/")
    age = models.PositiveIntegerField("Возраст")
    hobby = models.CharField("Хобби", max_length=200)
    work = models.CharField("Направления деятельности", max_length=200)
    profession = models.CharField("Профессия", max_length=150)
    phone_number = models.CharField("Номер телефона", max_length=20)
    email = models.EmailField("Email")

    class Meta:
        verbose_name = "Основная информация"
        verbose_name_plural = "Основная информация"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
