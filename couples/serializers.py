from rest_framework import serializers
from .models import Couple, ChecklistItem, BudgetCategory, BudgetExpense, Guest, Invitation, DressCodeBoard

class CoupleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Couple
        fields = '__all__'

class ChecklistItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChecklistItem
        fields = '__all__'
        read_only_fields = ['couple']

class BudgetCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = BudgetCategory
        fields = '__all__'
        read_only_fields = ['couple']

class BudgetExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = BudgetExpense
        fields = '__all__'

class GuestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Guest
        fields = '__all__'
        read_only_fields = ['token']

class InvitationSerializer(serializers.ModelSerializer):
    guest = GuestSerializer(read_only=True)
    class Meta:
        model = Invitation
        fields = '__all__'

class DressCodeBoardSerializer(serializers.ModelSerializer):
    class Meta:
        model = DressCodeBoard
        fields = '__all__'
        read_only_fields = ['couple']
