from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver
import logging
# create signals for handling the app logs
# logs must be added ot a file called employee_logs.log

logger = logging.getLogger('employee_status')

@receiver(post_delete, sender='employee.Employee')
def employee_delete_handler(sender, instance, **kwargs):
    # Logic to handle employee deletion
    logger.info(f"Employee {instance.id} with name {instance.name} has been deleted.")


@receiver(post_save, sender='employee.Employee')
def employee_save_handler(sender, instance, created, **kwargs):
    if created:
        logger.info(f"New Employee {instance.id} with name {instance.name} has been created.")
    else:
        logger.info(f"Employee {instance.id} with name {instance.name} has been updated.")
