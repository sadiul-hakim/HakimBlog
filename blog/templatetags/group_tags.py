from django import template

register = template.Library()


@register.filter
def has_group(user, group_names):
    """Usage: user|has_group:"Manager,Editor" (comma-separated = any of them)"""
    names = [n.strip() for n in group_names.split(",")]
    return user.groups.filter(name__in=names).exists()
