from rest_framework import serializers
from tracker.models import Project, Shot

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'


class ShotSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    artist_name = serializers.CharField(source='artist.username', read_only=True)

    class Meta:
        model = Shot
        fields = '__all__'