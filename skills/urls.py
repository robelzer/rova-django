from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import SkillCategoryViewSet

router = DefaultRouter()
router.register(r'skill-categories', SkillCategoryViewSet, basename='skillcategory')

urlpatterns = router.urls