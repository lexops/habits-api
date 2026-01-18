from pynamodb.models import Model
from pynamodb.attributes import UnicodeAttribute

HOST = "http://localhost:8001"

class Habit(Model):
    class Meta:
        table_name = "habits"
        host = HOST

    id = UnicodeAttribute(hash_key=True)
    name = UnicodeAttribute()
