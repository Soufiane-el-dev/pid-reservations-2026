
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import permission_required

from .models import Artist
from .forms import ArtistForm


def index(request):
    artists = Artist.objects.all()
    return render(request, "catalogue/index.html", {
        "artists": artists
    })


def show(request, artist_id):
    artist = get_object_or_404(Artist, id=artist_id)
    return render(request, "catalogue/show.html", {
        "artist": artist
    })


@permission_required("catalogue.add_artist", raise_exception=True)
def artist_create(request):
    if request.method == "POST":
        form = ArtistForm(request.POST)

        if form.is_valid():
            artist = form.save()
            messages.success(request, "Artiste créé avec succès.")
            return redirect("show", artist_id=artist.id)
    else:
        form = ArtistForm()

    return render(request, "catalogue/create.html", {
        "form": form
    })


@permission_required("catalogue.change_artist", raise_exception=True)
def artist_update(request, artist_id):

    artist = get_object_or_404(Artist, id=artist_id)

    if request.method == "POST":
        form = ArtistForm(request.POST, instance=artist)

        if form.is_valid():
            form.save()
            messages.success(request, "Artiste modifié avec succès.")
            return redirect("show", artist_id=artist.id)
    else:
        form = ArtistForm(instance=artist)

    return render(request, "catalogue/update.html", {
        "form": form,
        "artist": artist
    })

@permission_required("catalogue.delete_artist", raise_exception=True)
def artist_delete(request, artist_id):

    artist = get_object_or_404(Artist, id=artist_id)

    if request.method == "POST":
        artist.delete()
        messages.success(request, "Artiste supprimé avec succès.")
        return redirect("index")

    return render(request, "catalogue/delete.html", {
        "artist": artist
    })
