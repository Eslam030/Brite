from django.db.models.signals import post_migrate
from django.dispatch import receiver


@receiver(post_migrate)
def create_groups (sender , **kwargs):
    from django.contrib.auth.models import Group, Permission

    group_names = ['employee', 'HR']

    permission_mapping = {
        'employee': [
            'view_leaverequest',
            'add_leaverequest',
        ],
        'HR': [
            'view_leaverequest',
            'add_leaverequest',
            'change_leaverequest',
            'delete_leaverequest',
            'view_employee',
            'add_employee',
            'change_employee',
            'delete_employee',
            'sync_employee_data',
        ],
    }

    for group_name in group_names:
        group, created = Group.objects.get_or_create(name=group_name)
        print(group_name, created)
        if created:
            permissions = Permission.objects.filter(codename__in=permission_mapping[group_name])
            # if group_name == 'HR':
            #     # print(permissions)
            #     # print(permissions.count())
            #     # print(permissions.values_list('codename' , 'id', flat=True))
            #     raise Exception("test exception for Sentry")
            group.permissions.set(permissions)