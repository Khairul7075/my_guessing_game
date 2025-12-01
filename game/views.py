import random
from django.shortcuts import render

def home(request):
    # Initialize the game if not already started
    if 'number_to_guess' not in request.session:
        request.session['number_to_guess'] = random.randint(1, 100)
        request.session['attempts'] = 0

    feedback = ""
    if request.method == "POST":
        try:
            guess = int(request.POST.get("guess"))
            request.session['attempts'] += 1
            number_to_guess = request.session['number_to_guess']

            if guess < number_to_guess:
                feedback = "Too low! Try again."
            elif guess > number_to_guess:
                feedback = "Too high! Try again."
            else:
                feedback = f"🎉 Correct! You guessed it in {request.session['attempts']} attempts."
                # Reset game
                del request.session['number_to_guess']
                del request.session['attempts']
        except ValueError:
            feedback = "Please enter a valid number."

    return render(request, "game/home.html", {"feedback": feedback})
