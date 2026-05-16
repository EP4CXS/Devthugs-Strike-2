from django.http import HttpResponseRedirect
from django.shortcuts import render


def frontend_view(request):
    return render(request, "index.html")


def frontend_asset_redirect(request, asset_path: str):
    return HttpResponseRedirect(f"/static/frontend/{asset_path}")
