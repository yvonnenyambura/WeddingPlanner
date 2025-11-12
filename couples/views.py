from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import (
    Couple,
    ChecklistItem,
    BudgetCategory,
    BudgetExpense,
    Guest,
    Invitation,
    DressCodeBoard
)

from .serializers import (
    CoupleSerializer,
    ChecklistItemSerializer,
    BudgetCategorySerializer,
    BudgetExpenseSerializer,
    GuestSerializer,
    InvitationSerializer,
    DressCodeBoardSerializer
)

class CoupleViewSet(viewsets.ModelViewSet):
    queryset = Couple.objects.all()
    serializer_class = CoupleSerializer
    permission_classes = [IsAuthenticated]  # only logged-in users can access

class ChecklistItemViewSet(viewsets.ModelViewSet):
    serializer_class = ChecklistItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ChecklistItem.objects.filter(couple=self.request.user.couple_profile)

    def perform_create(self, serializer):
        serializer.save(couple=self.request.user.couple_profile)

class BudgetCategoryViewSet(viewsets.ModelViewSet):
    serializer_class = BudgetCategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return BudgetCategory.objects.filter(couple=self.request.user.couple_profile)

    def perform_create(self, serializer):
        serializer.save(couple=self.request.user.couple_profile)

class BudgetExpenseViewSet(viewsets.ModelViewSet):
    serializer_class = BudgetExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return BudgetExpense.objects.filter(category__couple=self.request.user.couple_profile)
    
class GuestViewSet(viewsets.ModelViewSet):
    serializer_class = GuestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Guest.objects.filter(couple=self.request.user.couple_profile)

    @action(detail=True, methods=['post'])
    def rsvp(self, request, pk=None):
        guest = self.get_object()
        status_choice = request.data.get('rsvp_status')
        if status_choice not in ['accepted', 'declined']:
            return Response({'error': 'Invalid RSVP choice'}, status=status.HTTP_400_BAD_REQUEST)
        guest.rsvp_status = status_choice
        guest.save()
        return Response({'status': f'RSVP updated to {status_choice}'})


class InvitationViewSet(viewsets.ModelViewSet):
    serializer_class = InvitationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Invitation.objects.filter(guest__couple=self.request.user.couple_profile)

class DressCodeBoardViewSet(viewsets.ModelViewSet):
    serializer_class = DressCodeBoardSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return DressCodeBoard.objects.filter(couple=self.request.user.couple_profile)

    def perform_create(self, serializer):
        serializer.save(couple=self.request.user.couple_profile)

class CoupleDashboardViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        couple = request.user.couple_profile
        data = {
            "checklist_progress": {
                "total": couple.checklist.count(),
                "done": couple.checklist.filter(is_done=True).count()
            },
            "budget": {
                "categories": couple.budget_categories.count(),
                "total_allocated": sum([c.allocated_amount for c in couple.budget_categories.all()]),
                "total_spent": sum([sum([e.amount for e in c.expenses.all()]) for c in couple.budget_categories.all()])
            },
            "guests": {
                "total": couple.guests.count(),
                "rsvps": couple.guests.filter(rsvp_status='accepted').count()
            }
        }
        return Response(data)


class AIChatViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['post'])
    def ask(self, request):
        question = request.data.get('question')
        if not question:
            return Response({"error":"Question required"}, status=400)
        return Response({"answer": f"AI answer placeholder for '{question}'"})
