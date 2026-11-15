from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
from django.utils.translation import gettext as _

class Coupon(models.Model):
    code=models.CharField(_('code'),max_length=50)
    valid_from=models.DateTimeField()
    valid_to=models.DateTimeField()
    discount=models.IntegerField(validators=[MinValueValidator(0),MaxValueValidator(100)])
    active=models.BooleanField()

    def __str__(self) -> str:
        return self.code