from rest_framework import serializers


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField()
    new_password = serializers.CharField()
    new_password2 = serializers.CharField()

    def validate(self, attrs):
        request = self.context['request']
        user = request.user

        old_password = attrs.get('old_password')
        new_password = attrs.get('new_password')
        new_password2 = attrs.get('new_password2')

        # проверка старого пароля
        if not user.check_password(old_password):
            raise serializers.ValidationError({
                "old_password": "Неверный старый пароль"
            })

        # проверка совпадения новых
        if new_password != new_password2:
            raise serializers.ValidationError({
                "new_password2": "Пароли не совпадают"
            })

        return attrs
