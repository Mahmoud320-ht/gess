from django.shortcuts import render
import random

def portfolio(request):
    message = ""
    number = random.randint(1, 10) 
    guess = request.GET.get("guess")   

    if guess:
        guess = int(guess)
        if guess == number:
            message = f"🎉 Correct! The number was {number}."
        else:
            message = f"❌ Wrong! You guessed {guess}, but the number was {number}."

    context = {
        "message": message,
    }
    return render(request, "portfolio/home.html", context)
