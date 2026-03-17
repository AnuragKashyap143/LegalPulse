from django.db import models
from django.contrib.auth.models import User


class PollVote(models.Model):
    """Anyone can vote once per IP address (no login required)."""
    CHOICES = [
        ('yes', 'Yes'),
        ('no', 'No'),
    ]
    ip_address = models.GenericIPAddressField()
    vote = models.CharField(max_length=3, choices=CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('ip_address',)  # one vote per IP
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.ip_address} - {self.vote}"


class PollComment(models.Model):
    """Only logged-in users can comment, once per IP address."""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    ip_address = models.GenericIPAddressField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('ip_address',)  # one comment per IP
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} ({self.ip_address})"
