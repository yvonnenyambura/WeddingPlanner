from django.db import models
from django.contrib.auth.models import User
from couples.models import Couple


# Vendor Categories 
VENDOR_CATEGORIES = [
    ('photographer', 'Photographer'),
    ('florist', 'Florist'),
    ('caterer', 'Caterer'),
    ('dj', 'DJ / Music'),
    ('planner', 'Event Planner'),
    ('venue', 'Venue'),
    ('makeup', 'Makeup Artist'),
    ('decor', 'Decoration'),
]

class Vendor(models.Model):
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='vendor_profile', 
        null=True,  
        blank=True 
    )
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=50, choices=VENDOR_CATEGORIES)
    description = models.TextField(blank=True)
    city = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    profile_image = models.ImageField(upload_to='vendors/profile/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # Analytics 
    total_bookings = models.IntegerField(default=0)
    average_rating = models.FloatField(default=0.0)
    profile_views = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.category})"

class VendorPortfolio(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='portfolio')
    image = models.ImageField(upload_to='vendors/portfolio/')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class VendorAvailability(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='availability')
    date = models.DateField()
    is_available = models.BooleanField(default=True)

class Booking(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='bookings')
    couple = models.ForeignKey(Couple, on_delete=models.CASCADE, related_name='bookings', null=True, blank=True)
    event_date = models.DateField()
    status_choices = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed')
    ]
    status = models.CharField(max_length=20, choices=status_choices, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.couple.full_name} - {self.vendor.name}"
    
class Review(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='reviews')
    couple = models.ForeignKey(Couple, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.couple.full_name} review for {self.vendor.name}"


class DiscountCode(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='discounts')
    code = models.CharField(max_length=20, unique=True)
    discount_percent = models.PositiveIntegerField()
    valid_from = models.DateField()
    valid_to = models.DateField()
    active = models.BooleanField(default=True)
