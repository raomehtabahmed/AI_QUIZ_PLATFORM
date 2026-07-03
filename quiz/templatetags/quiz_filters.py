from django import template

register = template.Library()


@register.filter
def get_item(dictionary, key):
    """Get item from dictionary safely"""
    if isinstance(dictionary, dict):
        return dictionary.get(key)
    return None


@register.filter
def subtract(value, arg):
    """Subtract the argument from the value"""
    try:
        return int(value) - int(arg)
    except (TypeError, ValueError):
        return 0
