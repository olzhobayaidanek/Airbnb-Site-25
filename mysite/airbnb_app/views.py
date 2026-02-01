from rest_framework import viewsets,generics,permissions,status
from .models import (Profile,Amenity,City,Property,PropertyImage,Booking,Review)
from .serializers import (PropertyListSerializers,PropertyDetailSerializers, PropertyImageSerializers,
                          BookingListSerializers,BookingDetailSerializers, ReviewListSerializers,ReviewDetailSerializers,
                          CitySerializers, AmenitySerializers, ProfileListSerializers,ProfileDetailSerializers,
                          UserSerializer,LoginSerializer)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from .filters import PropertyFilter
from .pagination import PropertyPagination

from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken


class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)




class ProfileListViewSet(generics.ListCreateAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileListSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Profile.objects.filter(id=self.request.user.id)

class ProfileDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Profile.objects.filter(id=self.request.user.id)

class AmenityViewSet(viewsets.ModelViewSet):
    queryset = Amenity.objects.all()
    serializer_class = AmenitySerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class PropertyListViewSet(generics.ListCreateAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyListSerializers
    filter_backends = [DjangoFilterBackend,SearchFilter]
    search_fields = ['city','property_type','max_guests','price_per_night']
    filterset_class = PropertyFilter
    pagination_class = PropertyPagination
    ordering_fields = ['price_per_night','created_date']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class PropertyDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class PropertyImageViewSet(viewsets.ModelViewSet):
    queryset = PropertyImage.objects.all()
    serializer_class = PropertyImageSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class BookingListViewSet(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingListSerializers
    permission_classes = [permissions.IsAuthenticated]

class BookingDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingDetailSerializers
    permission_classes = [permissions.IsAuthenticated]



class ReviewListViewSet(generics.ListCreateAPIView,):
    queryset = Review.objects.all()
    serializer_class =  ReviewListSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ReviewDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class =  ReviewDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]



