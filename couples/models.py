from django.db import models
from django.contrib.auth.models import User 
from django.utils.crypto import get_random_string

class Couple(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='couple_profile')
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    wedding_date = models.DateField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name


# Checklist & Task Management
class ChecklistItem(models.Model):
    couple = models.ForeignKey('couples.Couple', on_delete=models.CASCADE, related_name='checklist')
    task = models.CharField(max_length=255)
    due_date = models.DateField()
    priority = models.IntegerField(default=3)  # 1-high, 2-medium, 3-low
    is_done = models.BooleanField(default=False)
    tips = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


# Budget Planner
class BudgetCategory(models.Model):
    name = models.CharField(max_length=100)
    allocated_amount = models.DecimalField(max_digits=10, decimal_places=2)
    couple = models.ForeignKey('couples.Couple', on_delete=models.CASCADE, related_name='budget_categories')

class BudgetExpense(models.Model):
    category = models.ForeignKey(BudgetCategory, on_delete=models.CASCADE, related_name='expenses')
    description = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)


# Guest List & Digital Invitations
class Guest(models.Model):
    couple = models.ForeignKey('couples.Couple', on_delete=models.CASCADE, related_name='guests')
    name = models.CharField(max_length=255)
    email = models.EmailField()
    rsvp_status = models.CharField(max_length=50, choices=[('pending','Pending'),('accepted','Accepted'),('declined','Declined')], default='pending')

class Invitation(models.Model):
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE, related_name='invitations')
    message = models.TextField(blank=True)
    sent_at = models.DateTimeField(null=True, blank=True)

# Dress Code Inspiration Board
class DressCodeBoard(models.Model):
    couple = models.ForeignKey('couples.Couple', on_delete=models.CASCADE, related_name='dress_boards')
    image = models.ImageField(upload_to='dress_codes/')
    description = models.TextField(blank=True)
    theme_color = models.CharField(max_length=50, blank=True)


class Guest(models.Model):
    RSVP_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined')
    ]

    couple = models.ForeignKey('Couple', on_delete=models.CASCADE, related_name='guests')
    name = models.CharField(max_length=255)
    email = models.EmailField()
    rsvp_status = models.CharField(max_length=10, choices=RSVP_STATUS_CHOICES, default='pending')
    token = models.CharField(max_length=32, unique=True, editable=False)  # unique link token

    def save(self, *args, **kwargs):
        if not self.token:
            self.token = get_random_string(32)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.rsvp_status})"


class Invitation(models.Model):
    guest = models.OneToOneField(Guest, on_delete=models.CASCADE, related_name='invitation')
    message = models.TextField(blank=True, default='You are invited to our wedding!')
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invitation for {self.guest.name}"