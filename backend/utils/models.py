import ulid
from django.db import models

def generate_ulid_as_str():
    return str(ulid.new())

class UlidModel(models.Model):
    # Используем CharField, так как стандартного ULIDField в Django нет,
    # либо используем UUIDField, но конвертируем (ULID совместим с UUID).
    # Для простоты и совместимости с JSON API лучше CharField 26 символов.
    id = models.CharField(
        primary_key=True,
        default=generate_ulid_as_str,
        max_length=26,
        editable=False
    )

    class Meta:
        abstract = True