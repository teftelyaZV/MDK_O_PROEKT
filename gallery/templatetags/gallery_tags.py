from django import template
from gallery.models import Exhibit, Exhibition

register = template.Library()


@register.simple_tag
def total_exhibits():
    return Exhibit.objects.count()


@register.inclusion_tag('tags/upcoming_exhibitions.html')
def show_upcoming_exhibitions(count=3):
    exhibitions = Exhibition.objects.order_by('-start_date')[:count]
    return {'exhibitions': exhibitions}


@register.filter
def century(value):
    try:
        year = int(value)
        c = (year - 1) // 100 + 1
        return f"{c} век"
    except (ValueError, TypeError):
        return "Век неизвестен"
