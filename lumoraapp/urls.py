from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    VendorViewSet,
    VendorPortfolioViewSet,
    VendorAvailabilityViewSet,
    BookingViewSet,
    ReviewViewSet,
    DiscountCodeViewSet,
    AdminDashboardViewSet,
    CoupleBookingViewSet,
    CoupleReviewViewSet
)

router = DefaultRouter()

# Admin / Vendor APIs
router.register(r'vendors', VendorViewSet, basename='vendor')
router.register(r'portfolios', VendorPortfolioViewSet, basename='portfolio')
router.register(r'availability', VendorAvailabilityViewSet, basename='availability')
router.register(r'bookings', BookingViewSet, basename='booking')
router.register(r'reviews', ReviewViewSet, basename='review')
router.register(r'discounts', DiscountCodeViewSet, basename='discount')
router.register(r'admin/dashboard', AdminDashboardViewSet, basename='admin-dashboard')

# Couple APIs
router.register(r'couple/bookings', CoupleBookingViewSet, basename='couple-booking')
router.register(r'couple/reviews', CoupleReviewViewSet, basename='couple-review')

urlpatterns = [
    path('', include(router.urls)),
    path('auth/', include('rest_framework.urls')),  # Adds login/logout for session auth
]
