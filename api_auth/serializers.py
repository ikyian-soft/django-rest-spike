from django.contrib.auth.models import User

from rest_framework.serializers import ModelSerializer, CharField, ValidationError

class RegitrationSerializer(ModelSerializer):
    password2 = CharField(style=dict(
        input_type='password'
    ), write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']
        
    def save(self):
        user = User(
            username=self.validated_data['username'],
            email=self.validated_data['email']
        )
        password1 = self.validated_data['password']
        password2 = self.validated_data['password2']
        if password1 != password2:
            raise ValidationError({'password': 'the passwords did not match'})
        user.set_password(password1)
        user.save()
        return user