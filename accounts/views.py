from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from tracker.models import Project, Shot, Review, Notification
from django.utils.timezone import now
from datetime import timedelta

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid Username or Password'})

    return render(request, 'login.html')


@login_required
def dashboard(request):
    upcoming = now().date() + timedelta(days=2)
    due_shots = Shot.objects.filter(
        due_date__lte=upcoming,
        status__in=['pending', 'wip']
    )

    for shot in due_shots:
        if shot.artist:
            Notification.objects.get_or_create(
                user=shot.artist,
                title=f"Deadline Near: {shot.shot_code}"
            )

    context = {
        'projects_count': Project.objects.count(),
        'shots_count': Shot.objects.count(),
        'reviews_count': Review.objects.filter(approved=False).count(),
        'notifications_count': Notification.objects.filter(
            user=request.user,
            is_read=False
        ).count()
    }

    return render(request, 'dashboard.html', context)


def user_logout(request):
    logout(request)
    return redirect('login')