from .views import (ProfileListViewSet,AmenityViewSet,CityViewSet,PropertyListViewSet,PropertyDetailViewSet,
                    ProfileDetailViewSet,PropertyImageViewSet ,BookingListViewSet,BookingDetailViewSet,
                    ReviewListViewSet,ReviewDetailViewSet,CustomLoginView,RegisterView,LogoutView)
from rest_framework import routers
from django.urls import path,include




router = routers.DefaultRouter()
router.register(r'amenity', AmenityViewSet, basename='amenity')
router.register(r'city', CityViewSet, basename='city')
router.register(r'property-images', PropertyImageViewSet, basename='property_image')


urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('property/', PropertyListViewSet.as_view(),name='property-list'),
    path('property/<int:pk>/', PropertyDetailViewSet.as_view(),name='property-detail'),

    path('profile/', ProfileListViewSet.as_view(), name='profile-list'),
    path('profile/<int:pk>/', ProfileDetailViewSet.as_view(), name='profile-detail'),

    path('booking/',BookingListViewSet.as_view(), name='booking-list'),
    path('booking/<int:pk>/', BookingDetailViewSet.as_view(), name='booking-detail'),

    path('review/', ReviewListViewSet.as_view(), name='review-list'),
    path('review/<int:pk>/', ReviewDetailViewSet.as_view(), name='review-detail'),

]