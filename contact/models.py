from django.db import models
from django.core.validators import EmailValidator

class ContactSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(validators=[EmailValidator()])
    subject = models.CharField(max_length=200)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-submitted_at']
        verbose_name_plural = "Contact Submissions"

    def __str__(self):
        return f"{self.subject} - {self.name}"