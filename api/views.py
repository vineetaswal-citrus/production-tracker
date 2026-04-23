from rest_framework.decorators import api_view
from rest_framework.response import Response
from tracker.models import Project, Shot
from .serializers import ProjectSerializer, ShotSerializer


@api_view(['GET'])
def projects_api(request):
    data = ProjectSerializer(Project.objects.all(), many=True).data
    return Response(data)


@api_view(['GET'])
def shots_api(request):
    shots = Shot.objects.select_related('project', 'artist').all()
    data = ShotSerializer(shots, many=True).data
    return Response(data)