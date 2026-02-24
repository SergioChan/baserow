from django.utils.functional import lazy

from rest_framework import serializers

from baserow.contrib.database.fields.registries import field_type_registry
from baserow.contrib.database.views.models import GridViewFieldOptions
from baserow.contrib.database.views.registries import view_aggregation_type_registry


def get_allowed_aggregation_types():
    all_type_names = view_aggregation_type_registry.get_types()

    def is_allowed(agg_type_name: str) -> bool:
        agg_type = view_aggregation_type_registry.get(agg_type_name)
        return agg_type.allowed_in_view

    return [
        agg_type_name for agg_type_name in all_type_names if is_allowed(agg_type_name)
    ]


class DefaultValueField(serializers.JSONField):
    """Custom field for serializing/deserializing the default_value JSON field."""

    def _get_field_instance(self):
        view = self.context.get("view")
        field_id = self.context.get("field_id")

        field_option = view.get_field_options().get(field_id=field_id)
        return field_option.field.specific

    def _get_field_type_serializer(self, field_type_name, field_instance):
        field_type = field_type_registry.get(field_type_name)
        return field_type.get_serializer_field(instance=field_instance, required=False)

    def to_representation(self, value):
        """
        Convert the internal value to a serialized representation.
        Called when reading data (e.g., GET requests).
        """
        if value is None or not isinstance(value, dict):
            return value

        field_type_name = value.get("field_type")
        if not field_type_name:
            return value

        field_instance = self._get_field_instance()
        serializer_field = self._get_field_type_serializer(
            field_type_name, field_instance
        )
        if serializer_field is None:
            return value

        # Serialize the 'value' using the field type's serializer
        raw_value = value.get("value")
        try:
            serialized_value = serializer_field.to_representation(raw_value)
            return {
                **value,
                "value": serialized_value,
            }
        except Exception:
            return value

    def to_internal_value(self, data):
        """
        Convert the serialized data to an internal Python value.
        Called when writing data (e.g., POST/PATCH requests).
        """
        if data is None or not isinstance(data, dict):
            return data

        field_type_name = data.get("field_type")
        if not field_type_name:
            raise serializers.ValidationError({"field_type": "This field is required."})

        field_instance = self._get_field_instance()

        print(f"{field_instance=}")

        serializer_field = self._get_field_type_serializer(
            field_type_name, field_instance
        )
        if serializer_field is None:
            raise serializers.ValidationError(
                {"field_type": f"Unknown field type: {field_type_name}."}
            )

        # Deserialize the 'value' using the field type's serializer
        raw_value = data.get("value")
        try:
            internal_value = serializer_field.to_internal_value(raw_value)
            return {
                **data,
                "value": internal_value,
            }
        except serializers.ValidationError:
            raise
        except Exception as e:
            raise serializers.ValidationError({"value": str(e)})


class GridViewFieldOptionsSerializer(serializers.ModelSerializer):
    aggregation_raw_type = serializers.ChoiceField(
        choices=lazy(get_allowed_aggregation_types, list)(),
        help_text=GridViewFieldOptions._meta.get_field(
            "aggregation_raw_type"
        ).help_text,
        required=False,
        allow_blank=True,
    )
    default_value = DefaultValueField(required=False, allow_null=True)

    class Meta:
        model = GridViewFieldOptions
        fields = (
            "width",
            "hidden",
            "order",
            "aggregation_type",
            "aggregation_raw_type",
            "default_value",
        )


class GridViewFilterSerializer(serializers.Serializer):
    field_ids = serializers.ListField(
        allow_empty=False,
        required=False,
        default=None,
        child=serializers.IntegerField(),
        help_text="Only the fields related to the provided ids are added to the "
        "response. If None are provided all fields will be returned.",
    )
    row_ids = serializers.ListField(
        allow_empty=False,
        child=serializers.IntegerField(),
        help_text="Only rows related to the provided ids are added to the response.",
    )
