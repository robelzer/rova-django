from django.contrib import admin
from .models import SkillCategory, Skill

@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    ordering = ('order',)

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'get_level_display', 'order', 'featured')
    list_filter = ('category', 'level', 'featured')
    ordering = ('category__order', 'order')
    search_fields = ('name',)