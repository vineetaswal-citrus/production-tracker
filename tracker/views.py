from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import HttpResponse
import openpyxl
from django.utils.timezone import now
from .models import Project, Shot, Review, Comment, Notification, Profile
from datetime import timedelta

from .models import Project, Shot, Review


@login_required
def project_list(request):
    projects = Project.objects.all()
    return render(request, 'project_list.html', {'projects': projects})


@login_required
def project_add(request):
    if request.method == 'POST':
        Project.objects.create(
            name=request.POST['name'],
            client=request.POST['client'],
            start_date=request.POST['start_date'],
            due_date=request.POST['due_date']
        )
        return redirect('project_list')
    return render(request, 'project_add.html')


@login_required
def project_edit(request, id):
    project = get_object_or_404(Project, id=id)

    if request.method == 'POST':
        project.name = request.POST['name']
        project.client = request.POST['client']
        project.start_date = request.POST['start_date']
        project.due_date = request.POST['due_date']
        project.save()
        return redirect('project_list')

    return render(request, 'project_edit.html', {'project': project})


@login_required
def project_delete(request, id):
    project = get_object_or_404(Project, id=id)
    project.delete()
    return redirect('project_list')


@login_required
def shot_list(request):
    shots = Shot.objects.select_related('project', 'artist').all()

    search = request.GET.get('search')
    status = request.GET.get('status')

    if search:
        shots = shots.filter(shot_code__icontains=search)

    if status:
        shots = shots.filter(status=status)

    return render(request, 'shot_list.html', {'shots': shots})


@login_required
def shot_add(request):
    projects = Project.objects.all()
    users = User.objects.all()

    if request.method == 'POST':
        upload_file = request.FILES.get('upload')

        Shot.objects.create(
            project_id=request.POST['project'],
            shot_code=request.POST['shot_code'],
            artist_id=request.POST['artist'],
            status=request.POST['status'],
            priority=request.POST['priority'],
            due_date=request.POST['due_date'],
            notes=request.POST['notes'],
            upload=upload_file
        )
        return redirect('shot_list')

    return render(request, 'shot_add.html', {'projects': projects, 'users': users})


@login_required
def review_list(request):
    reviews = Review.objects.select_related('shot', 'reviewer').all()
    return render(request, 'review_list.html', {'reviews': reviews})


@login_required
def review_add(request, shot_id):
    shot = get_object_or_404(Shot, id=shot_id)

    if request.method == 'POST':
        approved = request.POST['approved'] == 'true'

        Review.objects.create(
            shot=shot,
            version=request.POST['version'],
            comment=request.POST['comment'],
            approved=approved,
            reviewer=request.user
        )

        shot.status = 'approved' if approved else 'rejected'
        shot.save()

        return redirect('review_list')

    return render(request, 'review_add.html', {'shot': shot})


@login_required
def export_shots_excel(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Shots"

    ws.append(['Shot Code', 'Project', 'Artist', 'Status', 'Priority', 'Due Date'])

    for shot in Shot.objects.all():
        ws.append([
            shot.shot_code,
            shot.project.name,
            shot.artist.username if shot.artist else '',
            shot.status,
            shot.priority,
            str(shot.due_date)
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=shots.xlsx'
    wb.save(response)
    return response


@login_required
def comments_page(request, shot_id):
    shot = get_object_or_404(Shot, id=shot_id)

    if request.method == 'POST':
        Comment.objects.create(
            shot=shot,
            user=request.user,
            message=request.POST['message']
        )
        return redirect('comments_page', shot_id=shot.id)

    comments = Comment.objects.filter(shot=shot).order_by('-created_at')
    return render(request, 'comments.html', {'shot': shot, 'comments': comments})


@login_required
def notifications_page(request):
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'notifications.html', {'notifications': notifications})