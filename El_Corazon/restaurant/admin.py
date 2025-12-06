from django.contrib import admin
from .models import Category, Dish, Reservation, Table, Review


admin.site.register(Category)
admin.site.register(Dish)
admin.site.register(Reservation)
admin.site.register(Table)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("name", "rating", "created_at", "is_approved")
    list_filter = ("rating", "is_approved", "created_at")
    search_fields = ("name", "comment")
    list_editable = ("is_approved",)
