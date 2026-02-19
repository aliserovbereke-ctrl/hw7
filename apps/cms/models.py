from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class MySkills(models.Model):
    title = models.CharField("Название навыка", max_length=150)
    description = models.TextField("Описание навыка")
    image = models.ImageField("Фото навыка", upload_to="skills/")
    tags = models.CharField("Теги", max_length=200)
    level = models.PositiveIntegerField(
        "Уровень владения",
        validators=[MinValueValidator(1), MaxValueValidator(100)]
    )

    class Meta:
        verbose_name = "Навык"
        verbose_name_plural = "Навыки"

    def __str__(self):
        return self.title

