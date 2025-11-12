from rest_framework import serializers
from .models import Vendor, VendorPortfolio, VendorAvailability, Booking, Review, DiscountCode

# Vendor Serializer
class VendorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vendor
        fields = '__all__'


# Vendor Portfolio Serializer
class VendorPortfolioSerializer(serializers.ModelSerializer):
    vendor = serializers.SlugRelatedField(
        queryset=Vendor.objects.all(),
        slug_field='name'  # Shows vendor names in the API
    )

    class Meta:
        model = VendorPortfolio
        fields = '__all__'


# Vendor Availability Serializer
class VendorAvailabilitySerializer(serializers.ModelSerializer):
    vendor = serializers.SlugRelatedField(
        queryset=Vendor.objects.all(),
        slug_field='name'
    )

    class Meta:
        model = VendorAvailability
        fields = '__all__'


# Booking Serializer
class BookingSerializer(serializers.ModelSerializer):
    vendor = serializers.SlugRelatedField(
        queryset=Vendor.objects.all(),
        slug_field='name'
    )

    class Meta:
        model = Booking
        fields = '__all__'
        read_only_fields = ['couple']  # Couple is auto-assigned


# Review Serializer
class ReviewSerializer(serializers.ModelSerializer):
    vendor = serializers.SlugRelatedField(
        queryset=Vendor.objects.all(),
        slug_field='name'
    )

    class Meta:
        model = Review
        fields = '__all__'
        read_only_fields = ['couple']  # Couple is auto-assigned


# Discount Code Serializer
class DiscountCodeSerializer(serializers.ModelSerializer):
    vendor = serializers.SlugRelatedField(
        queryset=Vendor.objects.all(),
        slug_field='name'
    )

    class Meta:
        model = DiscountCode
        fields = '__all__'
