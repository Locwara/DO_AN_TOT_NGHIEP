from django.db import models
from django.conf import settings
from django.utils import timezone


class DockerTemplate(models.Model):
    name = models.CharField(max_length=100, unique=True)
    display_name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    docker_image = models.CharField(max_length=255)
    language = models.CharField(max_length=50, blank=True, null=True)
    base_os = models.CharField(max_length=50, default='archlinux')
    default_packages = models.JSONField(default=list, blank = True)
    icon_url = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'docker_templates'
        verbose_name = 'Docker Template'


    def __str__(self):
        return self.display_name 


class Project(models.Model):
    STATUS_CHOICES = [
        ('running', 'Running'),
        ('stopped', 'Stopped'),
        ('error', 'Error'),
        ('creating', 'Creating'),
        ('deleting', 'Deleting'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='ai_conversations')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)

    container_id = models.CharField(max_length=64, unique = True, blank= True, null= True)
    template = models.ForeignKey(DockerTemplate, on_delete=models.SET_NULL , null= True, blank=True, related_name='projects')
    status = models.CharField(max_length=20, choices = STATUS_CHOICES, default='stopped', db_index= True)


    cpu_limit = models.DecimalField(max_digits=3, decimal_places=1, default=0.5)
    memory_limit_mb = models.IntegerField(default=512)
    storage_used_mb = models.IntegerField(default=0)

    container_port = models.IntegerField(blank=True, null=True)
    public_url = models.TextField(blank=True, null=True)
    ide_url = models.TextField(blank=True, null=True)

    last_active_at = models.DateTimeField(blank=True, null=True)
    auto_stop_minutes = models.IntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now = True)

    class Meta:
        db_table = 'projects'
        unique_together = [['user', 'name']]
        indexes = [
            models.Index(fields=['status']), 
            models.Index(fields=['container_id']),
        ]
    def __str__(self):
        return f"{self.name}"


