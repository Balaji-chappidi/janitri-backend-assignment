#django imports
from django.contrib.auth import authenticate, login

#django restframework imports
from rest_framework.views import APIView
from rest_framework import status

#local imports
from core.response import Response
from . import models, validators
from core import general
from core.exceptions import SerializerError


class UserRegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        context = {
            'success': 1,
            'message': 'Successfully Registered User.',
            'data': {}
        }
        http_status = status.HTTP_200_OK
        try:
            validator = validators.UserRegisterValidator(data=request.data)
            if not validator.is_valid():
                raise Exception(validator.errors)
            validated_data = validator.validated_data
            if models.CustomUser.objects.filter(email=validated_data['email'],is_active=True).exists():
                raise Exception('Email already registered.')
            country_obj = models.Country.objects.filter(id=validated_data['country_id'], is_active=True).first()
            validated_data['country'] = country_obj
            user_obj = models.CustomUser.objects.create_user(**validated_data)
            if not user_obj:
                raise Exception('Unable to register user.')
        except Exception as e:
            context['success'] = 0
            context['message'] = str(e)
            http_status = status.HTTP_500_INTERNAL_SERVER_ERROR
        return Response(data=context, status=http_status)
    
class UserLoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        context = {
            'success': 1,
            'message': 'Successfully Logged In.',
            'data': {}
        }
        http_status = status.HTTP_200_OK

        try:
            validator = validators.UserLoginValidator(data=request.data)
            if not validator.is_valid():
                raise SerializerError(validator.errors)
            validated_data = validator.validated_data
            if not models.CustomUser.objects.filter(email=validated_data['email'],is_active=True).exists():
                raise Exception('No User registered with this email.')
            user = authenticate(self, email = validated_data['email'], password = validated_data['password'])
            if not user:
                raise Exception('Not an authenticated User.')
            login(request, user)
            tokens = general.get_tokens_for_user(user)
            context['data'] = { **context['data'], **tokens }

        except SerializerError as e:
            context['success'] = 0
            context['message'] = str(e)
            http_status = status.HTTP_400_BAD_REQUEST
        except Exception as e:
            context['success'] = 0
            context['message'] = str(e)
            http_status = status.HTTP_401_UNAUTHORIZED

        return Response(context, status=http_status)