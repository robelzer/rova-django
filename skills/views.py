from rest_framework import viewsets
from .models import SkillCategory
from .serializers import SkillCategorySerializer

class SkillCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SkillCategory.objects.prefetch_related('skills').all()
    serializer_class = SkillCategorySerializer