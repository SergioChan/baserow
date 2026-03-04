import datetime

from django.shortcuts import reverse

import pytest
from rest_framework.status import (
    HTTP_200_OK,
    HTTP_400_BAD_REQUEST,
)

from baserow.contrib.database.fields.field_types import DurationFieldType
from baserow.contrib.database.views.models import ViewDefaultValue


@pytest.mark.django_db
def test_get_default_values(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    text_field = data_fixture.create_text_field(table=table, name="Text")
    long_text_field = data_fixture.create_long_text_field(table=table, name="LongText")
    url_field = data_fixture.create_url_field(table=table, name="URL")
    email_field = data_fixture.create_email_field(table=table, name="Email")
    phone_field = data_fixture.create_phone_number_field(table=table, name="Phone")
    boolean_field = data_fixture.create_boolean_field(table=table, name="Boolean")
    number_field = data_fixture.create_number_field(
        table=table, name="Number", number_decimal_places=2
    )
    rating_field = data_fixture.create_rating_field(table=table, name="Rating")
    duration_field = data_fixture.create_duration_field(
        table=table, name="Duration", duration_format="h:mm"
    )
    single_select_field = data_fixture.create_single_select_field(
        table=table, name="SingleSelect"
    )
    option_a = data_fixture.create_select_option(
        field=single_select_field, value="Option A", color="blue"
    )
    multiple_select_field = data_fixture.create_multiple_select_field(
        table=table, name="MultipleSelect"
    )
    option_multi_a = data_fixture.create_select_option(
        field=multiple_select_field, value="Option A", color="blue"
    )
    option_multi_b = data_fixture.create_select_option(
        field=multiple_select_field, value="Option B", color="red"
    )
    linked_table = data_fixture.create_database_table(user=user)
    link_row_field = data_fixture.create_link_row_field(
        table=table, name="LinkRow", link_row_table=linked_table
    )
    grid = data_fixture.create_grid_view(table=table)
    # TODO: test null value

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    api_client.patch(
        url,
        {
            text_field.id: {"value": "Multi Test"},
            long_text_field.id: {
                "value": "This is a long text value\nwith multiple lines.",
            },
            url_field.id: {
                "value": "https://example.com",
            },
            email_field.id: {
                "value": "test@example.com",
            },
            phone_field.id: {
                "value": "+1234567890",
            },
            boolean_field.id: {"value": True},
            number_field.id: {"value": "999.99"},
            rating_field.id: {"value": 3},
            duration_field.id: {
                "value": 3600,  # 1 hour in seconds
            },
            single_select_field.id: {
                "value": option_a.id,
            },
            multiple_select_field.id: {
                "value": [option_multi_a.id, option_multi_b.id],
            },
            link_row_field.id: {
                "value": [1, 2, 3],
            },
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )

    response = api_client.get(
        url,
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )

    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json == {
        "1": {"field_type": "text", "value": "Multi Test"},
        "10": {"field_type": "single_select", "value": 1},
        "11": {"field_type": "multiple_select", "value": [2, 3]},
        "12": {"field_type": "link_row", "value": [1, 2, 3]},
        "2": {
            "field_type": "long_text",
            "value": "This is a long text value\nwith multiple lines.",
        },
        "3": {"field_type": "url", "value": "https://example.com"},
        "4": {"field_type": "email", "value": "test@example.com"},
        "5": {"field_type": "phone_number", "value": "+1234567890"},
        "6": {"field_type": "boolean", "value": True},
        "7": {"field_type": "number", "value": "999.99"},
        "8": {"field_type": "rating", "value": 3},
        "9": {"field_type": "duration", "value": 3600},
    }


@pytest.mark.django_db
def test_patch_default_values_text_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    text_field = data_fixture.create_text_field(table=table, name="Text")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {text_field.id: {"value": "Hello World"}},
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(text_field.id)] == {
        "field_type": "text",
        "value": "Hello World",
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=text_field)
    assert default_value.field_type == "text"
    assert default_value.value == "Hello World"


@pytest.mark.django_db
def test_patch_default_values_long_text_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    long_text_field = data_fixture.create_long_text_field(table=table, name="LongText")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            long_text_field.id: {
                "value": "This is a long text value\nwith multiple lines.",
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(long_text_field.id)] == {
        "field_type": "long_text",
        "value": "This is a long text value\nwith multiple lines.",
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=long_text_field)
    assert default_value.field_type == "long_text"
    assert default_value.value == "This is a long text value\nwith multiple lines."


@pytest.mark.django_db
def test_patch_default_values_url_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    url_field = data_fixture.create_url_field(table=table, name="URL")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            url_field.id: {
                "value": "https://example.com",
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(url_field.id)] == {
        "field_type": "url",
        "value": "https://example.com",
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=url_field)
    assert default_value.field_type == "url"
    assert default_value.value == "https://example.com"


@pytest.mark.django_db
def test_patch_default_values_email_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    email_field = data_fixture.create_email_field(table=table, name="Email")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            email_field.id: {
                "value": "test@example.com",
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(email_field.id)] == {
        "field_type": "email",
        "value": "test@example.com",
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=email_field)
    assert default_value.field_type == "email"
    assert default_value.value == "test@example.com"


@pytest.mark.django_db
def test_patch_default_values_phone_number_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    phone_field = data_fixture.create_phone_number_field(table=table, name="Phone")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            phone_field.id: {
                "value": "+1234567890",
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(phone_field.id)] == {
        "field_type": "phone_number",
        "value": "+1234567890",
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=phone_field)
    assert default_value.field_type == "phone_number"
    assert default_value.value == "+1234567890"


@pytest.mark.django_db
def test_patch_default_values_boolean_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    boolean_field = data_fixture.create_boolean_field(table=table, name="Boolean")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {boolean_field.id: {"value": True}},
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(boolean_field.id)] == {
        "field_type": "boolean",
        "value": True,
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=boolean_field)
    assert default_value.field_type == "boolean"
    assert default_value.value is True


@pytest.mark.django_db
def test_patch_default_values_number_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    number_field = data_fixture.create_number_field(
        table=table, name="Number", number_decimal_places=2
    )
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {number_field.id: {"value": "123.45"}},
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(number_field.id)] == {
        "field_type": "number",
        "value": "123.45",
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=number_field)
    assert default_value.field_type == "number"
    assert default_value.value == "123.45"


@pytest.mark.django_db
def test_patch_default_values_rating_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    rating_field = data_fixture.create_rating_field(table=table, name="Rating")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {rating_field.id: {"value": 3}},
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(rating_field.id)] == {
        "field_type": "rating",
        "value": 3,
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=rating_field)
    assert default_value.field_type == "rating"
    assert default_value.value == 3


@pytest.mark.django_db
def test_patch_default_values_duration_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    duration_field = data_fixture.create_duration_field(
        table=table, name="Duration", duration_format="h:mm"
    )
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            duration_field.id: {
                "value": 3600,  # 1 hour in seconds
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(duration_field.id)] == {
        "field_type": "duration",
        "value": 3600,
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=duration_field)
    assert default_value.field_type == "duration"

    value_from_json = DurationFieldType().deserialize_json_value(default_value.value)
    assert value_from_json == datetime.timedelta(seconds=3600)


@pytest.mark.django_db
def test_patch_default_values_single_select_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    single_select_field = data_fixture.create_single_select_field(
        table=table, name="SingleSelect"
    )
    option_a = data_fixture.create_select_option(
        field=single_select_field, value="Option A", color="blue"
    )
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            single_select_field.id: {
                "value": option_a.id,
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(single_select_field.id)] == {
        "field_type": "single_select",
        "value": option_a.id,
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=single_select_field)
    assert default_value.field_type == "single_select"
    assert default_value.value == option_a.id


@pytest.mark.django_db
def test_patch_default_values_multiple_select_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    multiple_select_field = data_fixture.create_multiple_select_field(
        table=table, name="MultipleSelect"
    )
    option_a = data_fixture.create_select_option(
        field=multiple_select_field, value="Option A", color="blue"
    )
    option_b = data_fixture.create_select_option(
        field=multiple_select_field, value="Option B", color="red"
    )
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            multiple_select_field.id: {
                "value": [option_a.id, option_b.id],
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(multiple_select_field.id)] == {
        "field_type": "multiple_select",
        "value": [option_a.id, option_b.id],
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=multiple_select_field)
    assert default_value.field_type == "multiple_select"
    assert default_value.value == [option_a.id, option_b.id]


@pytest.mark.django_db
def test_patch_default_values_link_row_field(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    linked_table = data_fixture.create_database_table(user=user)
    link_row_field = data_fixture.create_link_row_field(
        table=table, name="LinkRow", link_row_table=linked_table
    )
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            link_row_field.id: {
                "value": [1, 2, 3],
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(link_row_field.id)] == {
        "field_type": "link_row",
        "value": [1, 2, 3],
    }

    default_value = ViewDefaultValue.objects.get(view=grid, field=link_row_field)
    assert default_value.field_type == "link_row"
    assert default_value.value == [1, 2, 3]


# @pytest.mark.django_db
# def test_patch_default_values_clear_with_null(api_client, data_fixture):
#     user, token = data_fixture.create_user_and_token()
#     table = data_fixture.create_database_table(user=user)
#     text_field = data_fixture.create_text_field(table=table, name="Text")
#     grid = data_fixture.create_grid_view(table=table)

#     url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})

#     # First set a default value
#     api_client.patch(
#         url,
#         {text_field.id: {"value": "Initial"}},
#         format="json",
#         HTTP_AUTHORIZATION=f"JWT {token}",
#     )

#     # Then clear it
#     response = api_client.patch(
#         url,
#         {text_field.id: None},  # FIXME:
#         format="json",
#         HTTP_AUTHORIZATION=f"JWT {token}",
#     )
#     assert response.status_code == HTTP_200_OK, response.json()
#     response_json = response.json()
#     assert response_json[str(text_field.id)] is None  # FIXME:

#     # FIXME:
#     default_value = ViewDefaultValue.objects.get(view=grid, field=text_field)
#     assert default_value is None


# @pytest.mark.django_db
# def test_patch_default_values_invalid_field_type(api_client, data_fixture):
#     user, token = data_fixture.create_user_and_token()
#     table = data_fixture.create_database_table(user=user)
#     text_field = data_fixture.create_text_field(table=table, name="Text")
#     grid = data_fixture.create_grid_view(table=table)

#     url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
#     response = api_client.patch(
#         url,
#         {text_field.id: {"value": [1, 2, 3]}},
#         format="json",
#         HTTP_AUTHORIZATION=f"JWT {token}",
#     )

#     # FIXME:
#     assert response.status_code == HTTP_400_BAD_REQUEST, response.json()
#     response_json = response.json()
#     assert response_json["error"] == "ERROR_REQUEST_BODY_VALIDATION"


@pytest.mark.django_db
def test_patch_default_values_multiple_fields(api_client, data_fixture):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    text_field = data_fixture.create_text_field(table=table, name="Text")
    number_field = data_fixture.create_number_field(
        table=table, name="Number", number_decimal_places=2
    )
    boolean_field = data_fixture.create_boolean_field(table=table, name="Boolean")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:default_values", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            text_field.id: {"value": "Multi Test"},
            number_field.id: {"value": "999.99"},
            boolean_field.id: {"value": False},
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json[str(text_field.id)] == {
        "field_type": "text",
        "value": "Multi Test",
    }
    assert response_json[str(number_field.id)] == {
        "field_type": "number",
        "value": "999.99",
    }
    assert response_json[str(boolean_field.id)] == {
        "field_type": "boolean",
        "value": False,
    }

    default_value_text = ViewDefaultValue.objects.get(view=grid, field=text_field)
    assert default_value_text.field_type == "text"
    assert default_value_text.value == "Multi Test"

    default_value_number = ViewDefaultValue.objects.get(view=grid, field=number_field)
    assert default_value_number.field_type == "number"
    assert default_value_number.value == "999.99"

    default_value_boolean = ViewDefaultValue.objects.get(view=grid, field=boolean_field)
    assert default_value_boolean.field_type == "boolean"
    assert default_value_boolean.value is False
