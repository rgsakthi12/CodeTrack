
from django.contrib import admin
from .models import AssessmentFeedback

@admin.register(AssessmentFeedback)
class AssessmentFeedbackAdmin(admin.ModelAdmin):
    list_display = ('feedback', 'active', 'created_at')
    list_filter = ('active',)
