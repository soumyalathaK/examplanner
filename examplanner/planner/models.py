from django.db import models
from django.contrib.auth.models import User
from datetime import date

class Exam(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    exam_date = models.DateField()

    def days_left(self):
        return (self.exam_date - date.today()).days

    def study_suggestion(self):
        days = self.days_left()
        if days > 30:
            return "You have plenty of time! Study 2 hours daily and build a checklist."
        elif days > 7:
            return "Time is getting closer! Focus on weak topics: 4 hours daily."
        elif days > 0:
            return "Exam is near! Revise key points for 6+ hours and do mock tests."
        elif days == 0:
            return "Exam is TODAY! Quick revision only—trust your prep."
        else:
            return "This exam date has passed. Remove or edit if needed."