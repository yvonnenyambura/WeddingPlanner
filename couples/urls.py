from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GuestViewSet, InvitationViewSet

router = DefaultRouter()
router.register('guests', GuestViewSet, basename='guests')
router.register('invitations', InvitationViewSet, basename='invitations')

urlpatterns = [
    path('', include(router.urls)),
]
