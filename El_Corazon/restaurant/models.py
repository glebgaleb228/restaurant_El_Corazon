from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Категорія")

    def __str__(self):
        return self.name


class Dish(models.Model):
    name = models.CharField(max_length=200, verbose_name="Назва блюда")
    description = models.TextField(verbose_name="Опис", blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Ціна")
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="dishes",
        verbose_name="Категорія",
    )
    image = models.ImageField(
        upload_to="dishes/",
        blank=True,
        null=True,
        verbose_name="Фото",
    )

    def __str__(self):
        return self.name


class Table(models.Model):
    number = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="Номер столика",
    )
    capacity = models.PositiveIntegerField(
        default=2,
        verbose_name="Кількість місць",
    )
    location = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Розташування",
    )
    is_busy = models.BooleanField(
        default=False,
        verbose_name="Зайнятий",
    )

    class Meta:
        verbose_name = "Столик"
        verbose_name_plural = "Столики"
        ordering = ["number"]

    def __str__(self):
        return f"{self.number} (до {self.capacity} гостей)"

    @property
    def status_label(self):
        return "Зайнятий" if self.is_busy else "Вільний"


class Reservation(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ім'я клієнта")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    date = models.DateField(verbose_name="Дата бронювання")
    time = models.TimeField(verbose_name="Час бронювання")
    guests = models.PositiveIntegerField(verbose_name="Кількість гостей")
    table = models.ForeignKey(
        Table,
        on_delete=models.PROTECT,
        related_name="reservations",
        verbose_name="Столик",
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = "Бронювання"
        verbose_name_plural = "Бронювання"
        ordering = ["-date", "-time"]

    def __str__(self):
        if self.table:
            return f"{self.name} — {self.table} ({self.date} {self.time})"
        return f"{self.name} ({self.date} {self.time})"


class Review(models.Model):
    RATING_CHOICES = [
        (5, "5 ⭐"),
        (4, "4 ⭐"),
        (3, "3 ⭐"),
        (2, "2 ⭐"),
        (1, "1 ⭐"),
    ]

    name = models.CharField("Ім'я", max_length=50)
    rating = models.PositiveSmallIntegerField("Оцінка", choices=RATING_CHOICES)
    comment = models.TextField("Коментар")
    created_at = models.DateTimeField("Створено", auto_now_add=True)
    is_approved = models.BooleanField("Показувати на сайті", default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Відгук"
        verbose_name_plural = "Відгуки"

    def __str__(self):
        return f"{self.name} ({self.rating}⭐)"
