from django.shortcuts import render
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["tourism_db"]

def home(request):
    return render(request, "home.html")

def destinations(request):
    data = [
        {"name": "Ooty", "description": "Beautiful hill station"},
        {"name": "Goa", "description": "Famous for beaches"},
        {"name": "Manali", "description": "Snowy mountains"}
    ]
    return render(request, "destinations.html", {"data": data})

def itinerary(request):
    plan = []
    if request.method == "POST":
        place = request.POST.get("place")
        days = int(request.POST.get("days"))
        activities = [
            "Arrival and hotel check-in",
            "City sightseeing and local attractions",
            "Adventure activities / beach visit",
            "Shopping and cultural exploration",
            "Relaxation and departure"
        ]
        for i in range(days):
            activity = activities[i % len(activities)]
            plan.append(f"Day {i+1}: {activity} in {place}")
    return render(request, "itinerary.html", {"plan": plan})

def hotels(request):
    hotels = [
        {"name": "Taj Hotel", "price": "₹5000"},
        {"name": "Coorg Resort", "price": "₹3000"},
        {"name": "Manali Inn", "price": "₹2500"}
    ]
    return render(request, "hotels.html", {"hotels": hotels})

def reviews(request):
    if request.method == "POST":
        db.reviews.insert_one({
            "name": request.POST.get("name"),
            "review": request.POST.get("review")
        })
    reviews = list(db.reviews.find())
    return render(request, "reviews.html", {"reviews": reviews})
