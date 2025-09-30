from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from cats.models import Cat, Mission, Target


class CatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cat
        fields = ["id", "name", "experience", "breed", "salary"]


class TargetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Target
        fields = ["id", "name", "country", "notes", "is_completed"]
        updatable_fields = ["notes", "is_completed"]

    def update(self, instance, validated_data):
        if instance.is_completed:
            raise ValidationError("Target is already completed")
        instance.is_completed = validated_data.get("is_completed")
        instance.notes = validated_data.get("notes")
        instance.country = validated_data.get("country")
        instance.save()
        return instance


class MissionSerializer(serializers.ModelSerializer):
    targets = TargetSerializer(many=True, required=False, allow_empty=True)

    class Meta:
        model = Mission
        fields = ["id", "cat", "targets", "is_completed"]
        updatable_fields = ["cat", "targets", "is_completed"]

    def validate(self, attrs):
        targets_data = attrs.get("targets")
        if not targets_data:
            raise ValidationError("Field targets cannot be empty")
        if len(targets_data) > 3:
            raise ValidationError("There could not be more than 3 targets")
        if len(targets_data) < 1:
            raise ValidationError("No targets specified. Minimum targets are 1.")
        return attrs

    def create(self, validated_data):
        targets_data = validated_data.pop("targets")
        mission = Mission.objects.create(**validated_data)

        for target_data in targets_data:
            target = Target.objects.create(**target_data)
            mission.targets.add(target)

        return mission

    def update(self, instance, validated_data):
        if instance.is_completed:
            raise serializers.ValidationError("Cannot update a completed mission.")

        instance.is_completed = validated_data.get("is_completed")
        instance.cat = validated_data.get("cat")
        instance.target = validated_data.get("target")
        instance.save()
        return instance
