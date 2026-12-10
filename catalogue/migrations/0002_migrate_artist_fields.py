
from django.db import migrations, models


def transfer_artist_data(apps, schema_editor):
    Artist = apps.get_model("catalogue", "Artist")

    for artist in Artist.objects.using(schema_editor.connection.alias).all():
        # Conserver le nom existant dans firstname.
        artist.firstname = artist.name
        artist.lastname = "TEST"
        artist.save(update_fields=["firstname", "lastname"])


class Migration(migrations.Migration):

    dependencies = [
        ("catalogue", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="artist",
            name="firstname",
            field=models.CharField(max_length=60, null=True),
        ),

        migrations.AddField(
            model_name="artist",
            name="lastname",
            field=models.CharField(max_length=60, null=True),
        ),

        migrations.RunPython(
            transfer_artist_data,
            reverse_code=migrations.RunPython.noop,
        ),

        migrations.AlterField(
            model_name="artist",
            name="firstname",
            field=models.CharField(max_length=60),
        ),

        migrations.AlterField(
            model_name="artist",
            name="lastname",
            field=models.CharField(max_length=60),
        ),

        migrations.RemoveField(
            model_name="artist",
            name="biography",
        ),

        migrations.RemoveField(
            model_name="artist",
            name="name",
        ),

        migrations.AlterModelTable(
            name="artist",
            table="artists",
        ),
    ]
