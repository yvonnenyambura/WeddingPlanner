from rest_framework import viewsets, status, filters, serializers
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser, IsAuthenticated 
from django.db.models import Avg
from django.utils import timezone
from .models import Vendor, VendorPortfolio, VendorAvailability, Booking, Review, DiscountCode
from .serializers import (
    VendorSerializer,
    VendorPortfolioSerializer,
    VendorAvailabilitySerializer,
    BookingSerializer,
    ReviewSerializer,
    DiscountCodeSerializer
)

# Vendor ViewSet
class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all().order_by('-created_at')
    serializer_class = VendorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'city', 'category']
    ordering_fields = ['created_at', 'average_rating', 'total_bookings']

    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        """Get analytics for a vendor"""
        vendor = self.get_object()
        data = {
            "total_bookings": vendor.total_bookings,
            "average_rating": vendor.average_rating,
            "profile_views": vendor.profile_views,
            "reviews_count": vendor.reviews.count(),
        }
        return Response(data)


# Portfolio
class VendorPortfolioViewSet(viewsets.ModelViewSet):
    queryset = VendorPortfolio.objects.all()
    serializer_class = VendorPortfolioSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['vendor__name']


# Availability
class VendorAvailabilityViewSet(viewsets.ModelViewSet):
    queryset = VendorAvailability.objects.all()
    serializer_class = VendorAvailabilitySerializer


# Bookings
class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all().order_by('-created_at')
    serializer_class = BookingSerializer

    @action(detail=True, methods=['post'])
    def accept(self, request, pk=None):
        booking = self.get_object()
        booking.status = 'accepted'
        booking.save()
        return Response({'status': 'Booking accepted'}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        booking = self.get_object()
        booking.status = 'rejected'
        booking.save()
        return Response({'status': 'Booking rejected'}, status=status.HTTP_200_OK)


# Reviews
class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all().order_by('-created_at')
    serializer_class = ReviewSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['vendor__name', 'couple_name']


# Discounts
class DiscountCodeViewSet(viewsets.ModelViewSet):
    queryset = DiscountCode.objects.all()
    serializer_class = DiscountCodeSerializer

    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        discount = self.get_object()
        discount.active = False
        discount.save()
        return Response({'status': 'Discount deactivated'}, status=status.HTTP_200_OK)


# ADMIN DASHBOARD (NEW)
class AdminDashboardViewSet(viewsets.ViewSet):
    """Custom admin backend API endpoints"""
    permission_classes = [IsAdminUser]

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """📊 Admin summary statistics"""
        data = {
            "total_vendors": Vendor.objects.count(),
            "total_bookings": Booking.objects.count(),
            "total_reviews": Review.objects.count(),
            "active_discounts": DiscountCode.objects.filter(active=True).count(),
            "avg_vendor_rating": Vendor.objects.aggregate(Avg('average_rating'))['average_rating__avg'] or 0,
        }
        return Response(data)

    @action(detail=False, methods=['get'])
    def top_vendors(self, request):
        """🏆 List top-rated vendors"""
        vendors = Vendor.objects.order_by('-average_rating')[:5]
        serializer = VendorSerializer(vendors, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def recent_bookings(self, request):
        """🗓️ Recent bookings"""
        bookings = Booking.objects.order_by('-created_at')[:10]
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def approve_vendor(self, request, pk=None):
        """✅ Approve vendor account"""
        try:
            vendor = Vendor.objects.get(pk=pk)
            vendor.is_approved = True
            vendor.save()
            return Response({'message': f'{vendor.name} approved successfully!'})
        except Vendor.DoesNotExist:
            return Response({'error': 'Vendor not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=True, methods=['post'])
    def deactivate_vendor(self, request, pk=None):
        """🚫 Deactivate vendor"""
        try:
            vendor = Vendor.objects.get(pk=pk)
            vendor.is_active = False
            vendor.save()
            return Response({'message': f'{vendor.name} deactivated successfully!'})
        except Vendor.DoesNotExist:
            return Response({'error': 'Vendor not found'}, status=status.HTTP_404_NOT_FOUND)

class CoupleBookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(couple=self.request.user.couple_profile).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(couple=self.request.user.couple_profile)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        booking = self.get_object()
        if booking.status in ['pending', 'accepted']:
            booking.status = 'cancelled'
            booking.save()
            return Response({'status': 'Booking cancelled'})
        return Response({'error': 'Cannot cancel this booking'}, status=400)

class CoupleReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Review.objects.filter(couple=self.request.user.couple_profile).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(couple=self.request.user.couple_profile)
