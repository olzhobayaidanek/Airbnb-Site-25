from .models import Amenity, City,Property, Booking
from modeltranslation.translator import TranslationOptions,register

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('name','description','city','address','property_type','rules',)


@register(Booking)
class BookingTranslationOptions(TranslationOptions):
    fields = ('status',)