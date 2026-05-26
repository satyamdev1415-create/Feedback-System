from django.shortcuts import render, redirect
from .forms import FeedbackForm
from .models import Feedback
from django.contrib.auth.decorators import login_required

@login_required
def home(request):

    if request.method == 'POST':
        form = FeedbackForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = FeedbackForm()

    feedbacks = Feedback.objects.all().order_by('-created_at')

    context = {
        'form': form,
        'feedbacks': feedbacks
    }

    return render(request, 'home.html', context)