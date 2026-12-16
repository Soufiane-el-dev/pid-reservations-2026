
from django.db import models
from django.conf import settings


class Artist(models.Model):
    firstname = models.CharField(max_length=60)
    lastname = models.CharField(max_length=60)

    def __str__(self):
        return self.firstname + " " + self.lastname

    class Meta:
        db_table = "artists"


class Type(models.Model):
    type = models.CharField(max_length=60)

    def __str__(self):
        return self.type

    class Meta:
        db_table = "types"


class Locality(models.Model):
    postal_code = models.CharField(max_length=6)
    locality = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.postal_code} {self.locality}"

    class Meta:
        db_table = "localities"


class Price(models.Model):
    type = models.CharField(max_length=30)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=255)
    start_date = models.DateField(auto_now_add=True)
    end_date = models.DateField()

    def __str__(self):
        return f"{self.type} : {self.price} €"

    class Meta:
        db_table = "prices"

class Location(models.Model):
    slug = models.CharField(max_length=60, unique=True)
    designation = models.CharField(max_length=60)
    address = models.CharField(max_length=255)
    locality = models.ForeignKey(
        Locality,
        on_delete=models.RESTRICT,
        null=True,
        related_name="locations"
    )
    website = models.CharField(max_length=255, null=True)
    phone = models.CharField(max_length=30, null=True)

    def __str__(self):
        return self.designation

    class Meta:
        db_table = "locations"

class Reservation(models.Model):
    booking_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=60)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.RESTRICT,
        related_name="reservations"
    )

    def __str__(self):
        return f"{self.user} - {self.booking_date}"

    class Meta:
        db_table = "reservations"
