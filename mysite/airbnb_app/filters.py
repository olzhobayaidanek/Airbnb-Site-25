from django_filters import FilterSet
from .models import Property

class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {'city':['exact'],
                  'amenities':['exact'],
                  'price_per_night': ['gt', 'lt'],
                  }