# Uncomment the required imports before adding the code
from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from datetime import datetime

import logging
import json
from django.views.decorators.csrf import csrf_exempt
from .models import Review  # <-- ADDED THIS IMPORT

# Get an instance of a logger
logger = logging.getLogger(__name__)

# Create your views here.

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_request(request):
    if request.method == "POST":
        data = json.loads(request.body)
        username = data.get('userName')
        password = data.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return JsonResponse({"userName": username, "status": "Authenticated"})
        else:
            return JsonResponse({"userName": "", "status": "Invalid credentials"})
    return JsonResponse({"userName": "", "status": "Invalid request"})

# Create a `logout_request` view to handle sign out request
def logout_request(request):
    logout(request)
    return JsonResponse({"userName": "", "status": "Logged out"})

# Create a `get_dealer_reviews` view to render the reviews of a dealer
def get_dealer_reviews(request, dealer_id):
    if request.method == 'GET':
        reviews = Review.objects.filter(dealership=dealer_id)
        data = []
        for review in reviews:
            data.append({
                "id": review.id,
                "name": review.name,
                "dealership": review.dealership.id if hasattr(review.dealership, 'id') else review.dealership,
                "review": review.review,
                "purchase": review.purchase,
                "purchase_date": review.purchase_date.strftime('%Y-%m-%d') if review.purchase_date else None,
                "car_make": review.car_make,
                "car_model": review.car_model,
                "car_year": review.car_year,
                "sentiment": review.sentiment
            })
        return JsonResponse({"reviews": data})
    return JsonResponse({"error": "Method not allowed"}, status=405)

# Create a `registration` view to handle sign up request
# @csrf_exempt
# def registration_request(request):
# ...

# Update the `get_dealerships` view to render the index page with a list of dealerships
# def get_dealerships(request):
# ...

# Create a `get_dealer_details` view to render the dealer details
# def get_dealer_details(request, dealer_id):
# ...

# Create a `add_review` view to submit a review
# def add_review(request):
# ...
