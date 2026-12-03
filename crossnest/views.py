"""CrossNest landing page and nine Gaussian LMM power calculators.

The calculations run in the browser; these views render the shared Django
assets and supply URLs for all nine factor-count configurations.
"""

from django.http import Http404
from django.shortcuts import render
from django.urls import reverse
from django.templatetags.static import static
from pathlib import Path
import re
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


# The example gallery reads slide images directly from the source static directory.
# Re-run django-distill after adding slides; no manual JS manifest is needed.
EXAMPLE_IMAGE_DIR = Path(__file__).resolve().parent / "static" / "crossnest" / "examples"
EXAMPLE_PATTERN = re.compile(r"^slide-(\d+)\.(png|jpg|jpeg|webp)$", re.IGNORECASE)


def _slides_for(slug):
    directory = EXAMPLE_IMAGE_DIR / slug
    entries = []
    if directory.is_dir():
        for item in directory.iterdir():
            match = EXAMPLE_PATTERN.fullmatch(item.name) if item.is_file() else None
            if match:
                entries.append((int(match.group(1)), item.name))
    return [
        {"number": i + 1, "title": f"Slide {i + 1}",
         "src": static(f"crossnest/examples/{slug}/{filename}")}
        for i, (_, filename) in enumerate(sorted(entries))
    ]


def _example_catalog():
    return [{
        "fixed_count": f, "random_count": r,
        "slug": name,
        "title": f"{f} fixed × {r} random factor{'s' if r > 1 else ''}",
        "url": reverse(f"crossnest:example_{f}f_{r}r"),
        "calculator_url": reverse(f"crossnest:{name}"),
        "slide_count": len(_slides_for(name)),
    } for (f, r), (name, _) in CALCULATORS.items()]


def examples_index(request):
    context = _base_context()
    context.update(is_examples=True, example_catalog=_example_catalog())
    return render(request, "crossnest/examples_index.html", context)


def example_detail(request, fixed_count, random_count):
    try:
        slug, _ = CALCULATORS[(fixed_count, random_count)]
    except KeyError as exc:
        raise Http404("Unknown CrossNest example") from exc
    context = _base_context()
    context.update({
        "is_examples": True,
        "fixed_count": fixed_count,
        "random_count": random_count,
        "example_slug": slug,
        "example_title": (f"{fixed_count} fixed factor{'s' if fixed_count > 1 else ''} × "
                          f"{random_count} random factor{'s' if random_count > 1 else ''}"),
        "example_slides": _slides_for(slug),
        "example_index_url": reverse("crossnest:examples_index"),
        "example_calculator_url": reverse(f"crossnest:{slug}"),
    })
    return render(request, "crossnest/example_detail.html", context)


def about(request):
    context = _base_context()
    context['is_about'] = True
    return render(request, 'crossnest/about.html', context)


def landing(request):
    """Design selector links to all nine live CrossNest calculators."""
    context = _base_context()
    context['is_landing'] = True
    context['example_catalog'] = _example_catalog()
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
        "example_url": reverse(f"crossnest:example_{fixed_count}f_{random_count}r"),
        "calculator_title": (
            f"{['One', 'Two', 'Three'][fixed_count-1]} fixed "
            f"factor{'s' if fixed_count != 1 else ''} · "
            f"{['One', 'Two', 'Three'][random_count-1]} random "
            f"factor{'s' if random_count != 1 else ''}"
        ),
    })
    return render(request, template_name, context)
