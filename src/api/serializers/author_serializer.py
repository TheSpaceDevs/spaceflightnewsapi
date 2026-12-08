from rest_framework import serializers

from api.models.author import Author
from api.serializers.socials_serializer import SocialsSerializer


class AuthorSerializer(serializers.ModelSerializer):
    socials = SocialsSerializer(required=False, source="visible_socials")

    class Meta:  # pyrefly: ignore[bad-override]
        model = Author
        fields = ["name", "socials"]
