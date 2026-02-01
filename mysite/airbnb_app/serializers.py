from .models import (Profile,Amenity,City,Property,PropertyImage,Booking,Review)
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = Profile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class ProfileListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id','username','first_name','last_name']

class ProfileDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id','password','last_login','is_superuser','username','first_name','last_name','email',
                  'is_staff','is_active','date_joined','role','age','phone_number','avatar','date_registered',
                  'groups','user_permissions']



class PropertyImageSerializers(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = '__all__'


class AmenitySerializers(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = '__all__'


class CitySerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id','city_name']


class PropertyListSerializers(serializers.ModelSerializer):

    class Meta:
        model = Property
        fields = ['id','name','city']

    def get_price_per_nights(self, obj):
        return obj.price_for_two_nights()

class PropertyDetailSerializers(serializers.ModelSerializer):


    class Meta:
        model = Property
        fields = ['id','name','description','price_per_night','city','address','property_type','rules',
                  'max_guests','bedrooms','bathrooms','is_active','created_date','owner','amenities']

    def get_price_per_nights(self, obj):
        return obj.price_for_two_nights()


class BookingListSerializers(serializers.ModelSerializer):

    class Meta:
        model = Booking
        fields = ['id','status','property']


class BookingDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id','check_in','check_out','status','created_date','property','guest']





class ReviewListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id','rating','user']


class ReviewDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id','rating','user','text','created_date','property']
