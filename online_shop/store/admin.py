from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import UserProfile, Category, SubCategory, Product


class SubCategoryInline(admin.TabularInline):
    model = SubCategory
    extra = 1


admin.site.register(UserProfile)


@admin.register(Category)
class CategoryAdmin(TranslationAdmin):
    inlines = [SubCategoryInline]   # <-- вот сюда вставляем Inline


@admin.register(SubCategory)
class SubCategoryAdmin(TranslationAdmin):
    pass


@admin.register(Product)
class ProductAdmin(TranslationAdmin):
    pass
