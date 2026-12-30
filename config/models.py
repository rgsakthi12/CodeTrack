from django.db import models

class AssessmentFeedback(models.Model):

    feedback = models.TextField()

    active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "Assessment Admin Feedback"