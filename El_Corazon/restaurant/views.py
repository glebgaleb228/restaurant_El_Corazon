from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Avg, Count

from .models import Dish, Category, Table, Reservation, Review
from .forms import ReservationForm, ReviewForm


def menu(request):
    categories = Category.objects.prefetch_related("dishes").all()
    return render(request, "restaurant/menu.html", {"categories": categories})


def home(request):
    reviews_qs = Review.objects.all()
    latest_reviews = reviews_qs.order_by("-created_at")[:3]
    stats = reviews_qs.aggregate(avg_rating=Avg("rating"), count=Count("id"))

    return render(
        request,
        "restaurant/home.html",
        {
            "latest_reviews": latest_reviews,
            "reviews_avg": stats["avg_rating"],
            "reviews_count": stats["count"],
        },
    )


def about(request):
    return render(request, "restaurant/about.html")


def reservation(request):
    tables = Table.objects.all().order_by("number")
    busy_table_ids = list(
        Reservation.objects.values_list("table_id", flat=True)
    )

    if request.method == "POST":
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation_obj = form.save(commit=False)
            table = reservation_obj.table

            if not table:
                messages.error(request, "Будь ласка, оберіть столик.")
            elif table.id in busy_table_ids:
                messages.error(request, "Цей столик уже заброньований.")
            else:
                reservation_obj.save()
                messages.success(request, "Ваш столик успішно заброньований!")
                return redirect("reservation")
    else:
        form = ReservationForm()

    return render(
        request,
        "restaurant/reservation.html",
        {
            "form": form,
            "tables": tables,
            "busy_table_ids": busy_table_ids,
        },
    )


def choose_table_view(request):
    return render(request, "restaurant/tables.html")


def reservation_view(request):
    return redirect("reservation")


def reviews_view(request):
    reviews = Review.objects.all()

    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Дякуємо за ваш відгук!")
            return redirect("reviews")
    else:
        form = ReviewForm()

    return render(
        request,
        "restaurant/reviews.html",
        {
            "reviews": reviews,
            "form": form,
        },
    )
