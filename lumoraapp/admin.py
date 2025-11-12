from django.contrib import admin
from .models import Vendor, VendorPortfolio, VendorAvailability, Booking, Review, DiscountCode

admin.site.register(Vendor)
admin.site.register(VendorPortfolio)
admin.site.register(VendorAvailability)
admin.site.register(Booking)
admin.site.register(Review)
admin.site.register(DiscountCode)
