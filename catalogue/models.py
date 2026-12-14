
from django.db import models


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
