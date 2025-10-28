from django.db.models import ForeignKey, CASCADE, ManyToManyField
from django.db.models.fields import CharField
from django_ckeditor_5.fields import CKEditor5Field

from apps.models.base import UUIDBaseModel


class Test(UUIDBaseModel):
    user = ManyToManyField('apps.User',related_name='tests')
    question = CKEditor5Field()
    variant_a = CharField(max_length=255),
    variant_b = CharField(max_length=255),
    variant_c = CharField(max_length=255),
    variant_d = CharField(max_length=255),
    answer =CharField()

