from modeltranslation.translator import TranslationOptions, register
from .models import Category, Product, SubCategory

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(SubCategory)
class SubCategoryTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('product_name', 'description',)
