from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def congrats(request):
    return HttpResponse("Hello from Notes app.")


def notes_list(request):
    notes = [
        {
            "title": "Morning run",
            "description": "Morning sprint although 5-6km"
        },{
            "title": "Drink coffee",
            "description": "Filter coffee or espresso"
        },{
            "title": "Make a work",
            "description": "As best as possible"
        },{
            "title": "Make a hw",
            "description": "Finish homework with Django"
        },
    ]
    return render(request, "index.html", {"notes": notes})