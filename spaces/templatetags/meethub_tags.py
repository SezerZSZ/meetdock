from django import template

register = template.Library()

@register.filter
def status_badge(value):
    mapping = {
        'CONFIRMED': 'success',
        'PENDING': 'warning',
        'CANCELLED': 'secondary',
        'HIGH': 'danger',
        'MEDIUM': 'warning',
        'LOW': 'info',
    }
    return mapping.get(str(value).upper(), 'primary')

@register.simple_tag
def format_currency(amount):
    return f"€{amount:.2f}/hr"
