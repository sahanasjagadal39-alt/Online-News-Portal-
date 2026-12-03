from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import FeedbackForm
from django.contrib.auth.decorators import login_required
from django.urls import path
from . import views

def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            if request.user.is_authenticated:
                feedback.user = request.user
            feedback.save()
            messages.success(request, 'Thank you for your feedback!')
            return redirect('home')
    else:
        form = FeedbackForm()
    return render(request, 'feedback.html', {'form': form})


urlpatterns = [
    path('feedback/', views.feedback_view, name='feedback'),
]