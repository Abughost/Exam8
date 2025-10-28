import re
from typing import Any

from rest_framework.exceptions import ValidationError
from rest_framework.fields import IntegerField
from rest_framework.serializers import CharField, ModelSerializer, Serializer
from rest_framework_simplejwt.tokens import RefreshToken

from apps.models import User
from apps.models import Test
from apps.utils import check_phone


class UserModelSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = 'id', 'phone','first_name','last_name'

class TestModelSerializer(ModelSerializer):
    class Meta:
        model = Test
        fields = 'question','variant_a','variant_b','variant_c','variant_d'

class TestDetailModelSerializer(ModelSerializer):
    class Meta:
        model = Test
        fields = '__all__'
        # exclude = 'created_at','updated_at'

class LoginSerializer(Serializer):
    phone = CharField(max_length=9)
    password = CharField(max_length=255)
    token_class = RefreshToken
    user = None

    def validate(self, attrs):
        phone = attrs['phone']
        password = attrs['password']

        try:
            user = User.objects.get(phone=phone)
        except User.DoesNotExist:
            raise ValidationError({'phone': 'User not found'})
        self.user = user
        if user.password == password:
            return True
        return False

    def get_data(self):
        refresh = self.get_token(self.user)
        user_data = UserModelSerializer(self.user).data

        tokens = {
            'access token': str(refresh.access_token),
            'refresh token': str(refresh)
        }
        data = {
            'message': 'Valid Code',
            "token": {**tokens},
            'user_data': {**user_data}
        }
        return data

    @classmethod
    def get_token(cls, user):
        return cls.token_class.for_user(user)  # type: ignore


class SendCodeSerializer(Serializer):
    phone = CharField(default='901001010')
    first_name = CharField(max_length=255, default='Ali')
    last_name = CharField(max_length=255, default='Vali')
    password = CharField(max_length=255)

    def validate_phone(self, value):
        digits = re.findall(r'\d', value)
        if len(digits) < 9:
            raise ValidationError('Phone number must be at least 9 digits')
        phone = ''.join(digits)
        if len(phone) > 9 and phone.startswith('998'):
            phone = phone.removeprefix('998')
        return phone


class VerifyCodeSerializer(Serializer):
    phone = CharField(default='901001010')
    code = IntegerField()

    default_error_messages = {
        "no_active_account": "No active account found with the given credentials"
    }

    def validate_phone(self, value):
        digits = re.findall(r'\d', value)
        if len(digits) < 9:
            raise ValidationError('Phone number must be at least 9 digits')
        phone = ''.join(digits)
        if len(phone) > 9 and phone.startswith('998'):
            phone = phone.removeprefix('998')
        return phone


    def validate(self, attrs: dict[str, Any]) -> dict[Any, Any]:
        is_valid, data = check_phone(**attrs)
        if not is_valid:
            raise ValidationError({'message': 'invalid or expired code'})
        phone = attrs['phone']

        user , _ = User.objects.get_or_create(phone=phone,
                                                  first_name=data['first_name'],
                                                  last_name=data['last_name'],
                                                  password=data['password'])

        self.user = user
        attrs['user'] = self.user
        return attrs
