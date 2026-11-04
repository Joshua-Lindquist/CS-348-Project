from rest_framework import serializers
from.models import Location, Item

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = ('__all__')

        def validate_locationName(self, value):
            value = value.strip()
            if len(value) < 2:
                raise serializers.ValidationError("Must be longer than 2 characters.")
            return value

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ('__all__')

    def validate_itemName(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Item name cannot be blank.")
        return value