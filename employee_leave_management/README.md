# Employee Leave Management Module

## Installation 

To install this module, follow these steps:
- Clone the repository to your local machine.
- create you own virtual environment and activate it.
- Install the required dependencies using pip:
  ```
  pip install -r requirements.txt
  ```
- Run the database migrations to set up the necessary tables:
  ```
  python manage.py migrate
  ```
- make sure that the `.env` file is created and has all the needed variables.
- `.env` file should be in the root directory of the project.
- Start the development server:
  ```
  python manage.py runserver
  ```
   
## Notes about the design

- This module has 5 mains apps
- 1. `employees`: This app manages employee listing and sync from external sources.
- 2. `leaves`: This app handles leave requests, approvals, and tracking.
- 3. `authentication`: This app manages user authentication and permissions.
- 4. `system`: This app contains the mail management command or any other system configurations.
- 5. `users`: This app manages users creation and listing.

- Authentication
  - JWT authentication is used for securing the API endpoints.
  - JWT tokens are stored in HTTP-only cookies to enhance security.
  - Custom authentication class is implemented to handle JWT token validation.

- Utils 
  - `functions` module contains helper functions for common tasks such as generating new random passwords 
  - `mails` module contains functions for sending different types of email notifications (user creation mail).
  - `pagination` module contains custom pagination classes for API responses.
- Logging
  - A signal based logging mechanism is implemented to log important actions such as user creation, leave requests, and approvals.
  - The signal based will handle the direct operations like (create , update , delete) for single instance.
  - For the bulk operations the logging is handled directly in the views after the operation is performed.
  
- Permissions and groups
  - HR group is created with all the permissions related to employee and leave management.
  - employee group is created with limited permissions to view and request leaves.

- Enhancements
  - use celery for enqueuing the email sending tasks
  - use celery also in the sync employee process
  - After the sync process is done send a summary email and a notification with real time to the user who triggered the sync.

- Async Implementation 
  - Threading is used for handling the async employee sync process also we can use celery for this 
  - Why didn't use the async functions ? 
    - Because Django ORM does not fully support async operations yet.
    - Authentication classes like JWT also do not support async operations.
