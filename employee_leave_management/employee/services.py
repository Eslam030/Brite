import asyncio
from .models import Employee
import logging

async def load_employees_from_external_system() -> list[dict]:
    import json
    import asyncio

    return await asyncio.to_thread(
        lambda: json.load(open('employees.json'))['data']
    )


def log_actions (created, updated, deleted) -> None:


    logger = logging.getLogger('employee_status')

    for emp in created:
        logger.info(f"New Employee {emp.id} with name {emp.name} has been created.")

    for emp in updated:
        logger.info(f"Employee {emp.id} with name {emp.name} has been updated.")

    for emp in deleted:
        logger.info(f"Employee {emp.id} with name {emp.name} has been deleted.")

def log_sync_summary(created_count, updated_count, deleted_count) -> None:
    logger = logging.getLogger('employee_sync_results')
    logger.info(f"Employee sync summary: Created: {created_count}, Updated: {updated_count}, Deleted: {deleted_count}")

def sync_employees() -> None:
    # get the main data from external and internal system
    external_employees = asyncio.run(load_employees_from_external_system())
    existing_employees = Employee.objects.all()

    # map data to be easily accessible by the id
    external_employees_map = {emp['id']: emp for emp in external_employees}
    existing_employees_map = {emp.id: emp for emp in existing_employees}

    # get list of ids to perform the set operations
    external_employees_ids = set(external_employees_map.keys())
    existing_employees_ids = set(existing_employees_map.keys())

    # employees will be deleted are the ones not present in external system

    employees_ids_will_be_created = external_employees_ids - existing_employees_ids
    employees_ids_will_be_updated = external_employees_ids & existing_employees_ids

    employees_will_be_created = []
    employees_will_updated = []

    for emp_id in employees_ids_will_be_created:
        emp_data = external_employees_map[emp_id]
        employees_will_be_created.append(Employee(
            id=emp_data['id'],
            name=emp_data['name'],
            email=emp_data['email'],
            company_id=emp_data['company_id'],
            joining_date=emp_data['joining_date']
        ))


    for emp_id in employees_ids_will_be_updated:
        emp_data = external_employees_map[emp_id]
        emp = existing_employees_map[emp_id]
        emp.name = emp_data['name']
        emp.email = emp_data['email']
        emp.company_id = emp_data['company_id']
        emp.joining_date = emp_data['joining_date']
        employees_will_updated.append(emp)

    employees_will_be_deleted = existing_employees.exclude(id__in=external_employees_ids)
    employees_will_be_deleted.delete()

    Employee.objects.bulk_create(employees_will_be_created)
    Employee.objects.bulk_update(employees_will_updated, ['name', 'email'])

    log_actions(employees_will_be_created, employees_will_updated, employees_will_be_deleted)
    log_sync_summary(
        len(employees_will_be_created),
        len(employees_will_updated),
        employees_will_be_deleted.count()
    )

