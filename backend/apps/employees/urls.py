from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet, current_user, CustomTokenObtainPairView

router = DefaultRouter()
router.register(r'', EmployeeViewSet, basename='employee')

urlpatterns = [
    path('token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair_custom'),
    path('me/', current_user, name='current_user'),
    path('', include(router.urls)),
]
