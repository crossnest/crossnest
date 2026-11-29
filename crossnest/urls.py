"""CrossNest landing, About, and nine calculator URLs, exportable via django-distill."""

from django_distill import distill_path

from . import views

app_name = "crossnest"

urlpatterns = [
    distill_path("", views.landing, name="landing", distill_file="index.html"),
    distill_path("about.html", views.about, name="about", distill_file="about.html"),
    distill_path("one_fixed_one_random.html", views.calculator,
                 {"fixed_count": 1, "random_count": 1}, name="one_fixed_one_random"),
    distill_path("one_fixed_two_random.html", views.calculator,
                 {"fixed_count": 1, "random_count": 2}, name="one_fixed_two_random"),
    distill_path("one_fixed_three_random.html", views.calculator,
                 {"fixed_count": 1, "random_count": 3}, name="one_fixed_three_random"),
    distill_path("two_fixed_one_random.html", views.calculator,
                 {"fixed_count": 2, "random_count": 1}, name="two_fixed_one_random"),
    distill_path("two_fixed_two_random.html", views.calculator,
                 {"fixed_count": 2, "random_count": 2}, name="two_fixed_two_random"),
    distill_path("two_fixed_three_random.html", views.calculator,
                 {"fixed_count": 2, "random_count": 3}, name="two_fixed_three_random"),
    distill_path("three_fixed_one_random.html", views.calculator,
                 {"fixed_count": 3, "random_count": 1}, name="three_fixed_one_random"),
    distill_path("three_fixed_two_random.html", views.calculator,
                 {"fixed_count": 3, "random_count": 2}, name="three_fixed_two_random"),
    distill_path("three_fixed_three_random.html", views.calculator,
                 {"fixed_count": 3, "random_count": 3}, name="three_fixed_three_random"),
]
