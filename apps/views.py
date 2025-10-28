from random import randint

from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from yaml import serialize

from apps.models import Test
from apps.models.base import IsAdminOrReadOnly
from apps.serializers import (SendCodeSerializer, VerifyCodeSerializer, TestModelSerializer, LoginSerializer,
                              TestDetailModelSerializer)
from apps.utils import send_code

class TestListCreateAPIView(ListCreateAPIView):
    queryset = Test.objects.all()
    serializer_class = TestModelSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]

class TestRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Test.objects.all()
    serializer_class = TestDetailModelSerializer
    permission_classes = [IsAuthenticated,IsAdminOrReadOnly]

class TestHistoryListAPIView(ListAPIView):
    serializer_class = TestModelSerializer
    permission_classes = [IsAuthenticated,]

    def get_queryset(self):
        return Test.objects.filter(user=self.request.user)


class LoginAPIView(APIView):
    serializer_class = LoginSerializer

    def post(self,request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        return Response(serializer.get_data())

class SendCodeAPIView(APIView):
    serializer_class = SendCodeSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        phone = request.data['phone']
        code = randint(100_000, 999_999)
        valid, _ttl = send_code(phone, code, request.data)
        if valid:
            return Response({'message': "sms code sent"})
        return Response({'message':f'You have {_ttl} seconds left'})

class VerifyCodeAPIView(APIView):
    serializer_class = VerifyCodeSerializer

    def post(self, request, *args, **kwargs):
        serializer = VerifyCodeSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)


        return Response({"message":"Successfully registered"})
