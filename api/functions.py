from pytz import country_timezones
import string
from django.contrib.auth.models import User
from django.utils.crypto import get_random_string


def tz2country(tz):
    time_zone = f"{tz.split('/')[0].capitalize()}/{tz.split('/')[1].capitalize()}"
    for code, time in country_timezones.items():
        if time_zone in time:
            return {'status': 'success', 'response': code}
    return {'status': 'failed', 'response': 'Invalid Timezone'}


def generate_unique_username():
    """Generate a random unique username."""
    while True:
        username = 'user_' + get_random_string(8, allowed_chars=string.ascii_letters + string.digits)
        if not User.objects.filter(username=username).exists():
            return username


def generate_random_password():
    """Generate a random secure password."""
    return get_random_string(12)
