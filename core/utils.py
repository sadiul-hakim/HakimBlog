MANAGER = "Manager"
EDITOR = "Editor"


def in_groups(user, *group_names):
    """True if the user is authenticated and belongs to any of the given groups."""
    if not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    return user.groups.filter(name__in=group_names).exists()


def is_manager(user):
    return in_groups(user, MANAGER)


def is_manager_or_editor(user):
    return in_groups(user, MANAGER, EDITOR)
