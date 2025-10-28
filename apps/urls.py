from django.urls import path

from apps.serializers import LoginSerializer
from apps.views import (VerifyCodeAPIView, SendCodeAPIView, TestListCreateAPIView, LoginAPIView, TestHistoryListAPIView,
                        TestRetrieveUpdateDestroyAPIView,
                        )

urlpatterns = [
    path('auth/register', SendCodeAPIView.as_view(), name='send_code'),
    path('auth/verify-code', VerifyCodeAPIView.as_view(), name='verify_code'),
    path('auth/login',LoginAPIView.as_view(),name='login'),
    path('tests', TestListCreateAPIView.as_view(), name='test'),
    path('tests',TestRetrieveUpdateDestroyAPIView.as_view()),
    path('tests/history',TestHistoryListAPIView.as_view())
]