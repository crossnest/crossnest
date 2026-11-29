"""CrossNest landing page and nine Gaussian LMM power calculators.

The calculations run in the browser; these views render the shared Django
assets and supply URLs for all nine factor-count configurations.
"""

from django.http import Http404
from django.shortcuts import render
from django.urls import reverse
from django.conf import settings


# (number of fixed factors, number of random factors): (URL name, template)
CALCULATORS = {
    (1, 1): ("one_fixed_one_random", "home/crossnest_one_fixed_one_random.html"),
    (1, 2): ("one_fixed_two_random", "home/crossnest_one_fixed_two_random.html"),
    (1, 3): ("one_fixed_three_random", "home/crossnest_one_fixed_three_random.html"),
    (2, 1): ("two_fixed_one_random", "home/crossnest_two_fixed_one_random.html"),
    (2, 2): ("two_fixed_two_random", "home/crossnest_two_fixed_two_random.html"),
    (2, 3): ("two_fixed_three_random", "home/crossnest_two_fixed_three_random.html"),
    (3, 1): ("three_fixed_one_random", "home/crossnest_three_fixed_one_random.html"),
    (3, 2): ("three_fixed_two_random", "home/crossnest_three_fixed_two_random.html"),
    (3, 3): ("three_fixed_three_random", "home/three_fixed_three_random_design_ux_paired.html"),
}


def _base_context():
    """CrossNest-only identity; no personal-site dependencies."""
    return {
        'crossnest_author_url': settings.CROSSNEST_AUTHOR_URL,
        'crossnest_source_url': settings.CROSSNEST_SOURCE_URL,
        'crossnest_website_url': settings.CROSSNEST_WEBSITE_URL,
        'crossnest_home_url': reverse('crossnest:landing'),
    }


def about(request):
    context = _base_context()
    context['is_about'] = True
    return render(request, 'crossnest/about.html', context)


def landing(request):
    """Design selector links to all nine live CrossNest calculators."""
    context = _base_context()
    context['is_landing'] = True
    for (fixed_count, random_count), (url_name, _) in CALCULATORS.items():
        context[f"calc_{fixed_count}f_{random_count}r_url"] = reverse(
            f"crossnest:{url_name}"
        )
    return render(request, "home/crossnest_power_landing.html", context)


def calculator(request, fixed_count, random_count):
    """Render the requested design; no server-side simulation is performed."""
    try:
        _, template_name = CALCULATORS[(fixed_count, random_count)]
    except KeyError as exc:
        raise Http404("Unsupported CrossNest factor configuration") from exc

    context = _base_context()
    context.update({
        "fixed_count": fixed_count,
        "random_count": random_count,
        "calculator_title": (
            f"{['One', 'Two', 'Three'][fixed_count-1]} fixed "
            f"factor{'s' if fixed_count != 1 else ''} · "
            f"{['One', 'Two', 'Three'][random_count-1]} random "
            f"factor{'s' if random_count != 1 else ''}"
        ),
    })
    return render(request, template_name, context)
