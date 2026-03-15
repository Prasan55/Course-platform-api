from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView,TokenVerifyView
from . import views
urlpatterns = [
    path('studentapi/',views.StudentAPI.as_view()),
    path('studentapi/<int:pk>',views.EditStudentAPI.as_view()),
    path('courseapi/',views.GetCourseAPI.as_view()),
    path('courseapi/<int:pk>',views.EditCourseAPI.as_view()),
    path('instructorapi/',views.GetInstructorAPI.as_view()),
    path('instructorapi/<int:pk>',views.EditInstructorAPI.as_view()),
    path('token/',TokenObtainPairView.as_view()),
    path('refresh/',TokenRefreshView.as_view()),
    path('verifytoken/',TokenVerifyView.as_view())
]