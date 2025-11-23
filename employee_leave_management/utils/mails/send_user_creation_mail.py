from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.template.loader import render_to_string
User = get_user_model()
def send_user_creation_mail(user : User , password : str) -> None:
    """
    Sends an email to the newly created user with their login credentials.

    Args:
        user (User): The newly created user instance.
        password (str): The password assigned to the user.
    """
    template = render_to_string('user/user_creation.html', {
        'user' : user,
        'password' : password
    })

    send_mail(
        subject="Your Account Has Been Created",
        message="",
        from_email=None,
        recipient_list=[user.email],
        html_message=template
    )

    print("User creation email sent to:", user.email)
    print(password)