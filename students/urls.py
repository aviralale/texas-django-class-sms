# from django.urls import path
# from .views import StudentListView, StudentDetailView

# urlpatterns = [
#     path('students/', StudentListView.as_view(), name='student-list'),
#     path('students/<int:pk>/', StudentDetailView.as_view(), name='student-detail')
# ]

from rest_framework.routers import DefaultRouter
from .views import StudentViewSet

router = DefaultRouter()
router.register(r'students', StudentViewSet, basename='student')

urlpatterns = router.urls