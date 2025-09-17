from django.db import models
import uuid
import pytz
from django.conf import settings
from django.db.models.functions import Now

class CommonModel(models.Model):
    id = models.UUIDField(unique=True, default=uuid.uuid4, editable=False, primary_key=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True, db_default=Now())
    modified_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

    def last_updated(self):
        india_tz = pytz.timezone(settings.TIME_ZONE)
        datetime = self.modified_at.astimezone(india_tz)
        return datetime.strftime("%d %b,%y %H:%M %p")
    
    def created_time(self):
        india_tz = pytz.timezone(settings.TIME_ZONE)
        return self.created_at.astimezone(india_tz)