from django.shortcuts import reverse

import pytest
from rest_framework.status import (
    HTTP_200_OK,
    HTTP_400_BAD_REQUEST,
)

from baserow.contrib.database.views.models import GridViewFieldOptions


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_text_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    text_field = data_fixture.create_text_field(table=table, name="Text")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                text_field.id: {
                    "default_value": {"field_type": "text", "value": "Hello World"}
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(text_field.id)]["default_value"] == {
        "field_type": "text",
        "value": "Hello World",
    }

    field_options = GridViewFieldOptions.objects.get(grid_view=grid, field=text_field)
    assert field_options.default_value == {"field_type": "text", "value": "Hello World"}


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_long_text_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    long_text_field = data_fixture.create_long_text_field(table=table, name="LongText")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                long_text_field.id: {
                    "default_value": {
                        "field_type": "long_text",
                        "value": "This is a long text value\nwith multiple lines.",
                    }
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(long_text_field.id)]["default_value"] == {
        "field_type": "long_text",
        "value": "This is a long text value\nwith multiple lines.",
    }

    field_options = GridViewFieldOptions.objects.get(
        grid_view=grid, field=long_text_field
    )
    assert field_options.default_value == {
        "field_type": "long_text",
        "value": "This is a long text value\nwith multiple lines.",
    }


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_url_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    url_field = data_fixture.create_url_field(table=table, name="URL")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                url_field.id: {
                    "default_value": {
                        "field_type": "url",
                        "value": "https://example.com",
                    }
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(url_field.id)]["default_value"] == {
        "field_type": "url",
        "value": "https://example.com",
    }

    field_options = GridViewFieldOptions.objects.get(grid_view=grid, field=url_field)
    assert field_options.default_value == {
        "field_type": "url",
        "value": "https://example.com",
    }


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_email_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    email_field = data_fixture.create_email_field(table=table, name="Email")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                email_field.id: {
                    "default_value": {
                        "field_type": "email",
                        "value": "test@example.com",
                    }
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(email_field.id)]["default_value"] == {
        "field_type": "email",
        "value": "test@example.com",
    }

    field_options = GridViewFieldOptions.objects.get(grid_view=grid, field=email_field)
    assert field_options.default_value == {
        "field_type": "email",
        "value": "test@example.com",
    }


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_phone_number_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    phone_field = data_fixture.create_phone_number_field(table=table, name="Phone")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                phone_field.id: {
                    "default_value": {
                        "field_type": "phone_number",
                        "value": "+1234567890",
                    }
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(phone_field.id)]["default_value"] == {
        "field_type": "phone_number",
        "value": "+1234567890",
    }

    field_options = GridViewFieldOptions.objects.get(grid_view=grid, field=phone_field)
    assert field_options.default_value == {
        "field_type": "phone_number",
        "value": "+1234567890",
    }


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_boolean_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    boolean_field = data_fixture.create_boolean_field(table=table, name="Boolean")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                boolean_field.id: {
                    "default_value": {"field_type": "boolean", "value": True}
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(boolean_field.id)]["default_value"] == {
        "field_type": "boolean",
        "value": True,
    }

    field_options = GridViewFieldOptions.objects.get(
        grid_view=grid, field=boolean_field
    )
    assert field_options.default_value == {"field_type": "boolean", "value": True}


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_number_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    number_field = data_fixture.create_number_field(
        table=table, name="Number", number_decimal_places=2
    )
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                number_field.id: {
                    "default_value": {"field_type": "number", "value": "123.45"}
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(number_field.id)]["default_value"] == {
        "field_type": "number",
        "value": "123.45",
    }

    field_options = GridViewFieldOptions.objects.get(grid_view=grid, field=number_field)
    assert field_options.default_value == {"field_type": "number", "value": "123.45"}


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_rating_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    rating_field = data_fixture.create_rating_field(table=table, name="Rating")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                rating_field.id: {"default_value": {"field_type": "rating", "value": 3}}
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(rating_field.id)]["default_value"] == {
        "field_type": "rating",
        "value": 3,
    }

    field_options = GridViewFieldOptions.objects.get(grid_view=grid, field=rating_field)
    assert field_options.default_value == {"field_type": "rating", "value": 3}


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_duration_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    duration_field = data_fixture.create_duration_field(
        table=table, name="Duration", duration_format="h:mm"
    )
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                duration_field.id: {
                    "default_value": {
                        "field_type": "duration",
                        "value": 3600,  # 1 hour in seconds
                    }
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(duration_field.id)]["default_value"] == {
        "field_type": "duration",
        "value": 3600,
    }

    field_options = GridViewFieldOptions.objects.get(
        grid_view=grid, field=duration_field
    )
    assert field_options.default_value == {"field_type": "duration", "value": 3600}


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_single_select_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    single_select_field = data_fixture.create_single_select_field(
        table=table, name="SingleSelect"
    )
    option_a = data_fixture.create_select_option(
        field=single_select_field, value="Option A", color="blue"
    )
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                single_select_field.id: {
                    "default_value": {
                        "field_type": "single_select",
                        "value": option_a.id,
                    }
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(single_select_field.id)][
        "default_value"
    ] == {
        "field_type": "single_select",
        "value": option_a.id,
    }

    field_options = GridViewFieldOptions.objects.get(
        grid_view=grid, field=single_select_field
    )
    assert field_options.default_value == {
        "field_type": "single_select",
        "value": option_a.id,
    }


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_multiple_select_field(
    api_client, data_fixture
):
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

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                multiple_select_field.id: {
                    "default_value": {
                        "field_type": "multiple_select",
                        "value": [option_a.id, option_b.id],
                    }
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(multiple_select_field.id)][
        "default_value"
    ] == {
        "field_type": "multiple_select",
        "value": [option_a.id, option_b.id],
    }

    field_options = GridViewFieldOptions.objects.get(
        grid_view=grid, field=multiple_select_field
    )
    assert field_options.default_value == {
        "field_type": "multiple_select",
        "value": [option_a.id, option_b.id],
    }


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_link_row_field(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    linked_table = data_fixture.create_database_table(user=user)
    link_row_field = data_fixture.create_link_row_field(
        table=table, name="LinkRow", link_row_table=linked_table
    )
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                link_row_field.id: {
                    "default_value": {
                        "field_type": "link_row",
                        "value": [1, 2, 3],
                    }
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(link_row_field.id)]["default_value"] == {
        "field_type": "link_row",
        "value": [1, 2, 3],
    }

    field_options = GridViewFieldOptions.objects.get(
        grid_view=grid, field=link_row_field
    )
    assert field_options.default_value == {
        "field_type": "link_row",
        "value": [1, 2, 3],
    }


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_clear_with_null(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    text_field = data_fixture.create_text_field(table=table, name="Text")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})

    # First set a default value
    api_client.patch(
        url,
        {
            "field_options": {
                text_field.id: {
                    "default_value": {"field_type": "text", "value": "Initial"}
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )

    # Then clear it
    response = api_client.patch(
        url,
        {"field_options": {text_field.id: {"default_value": None}}},
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(text_field.id)]["default_value"] is None

    field_options = GridViewFieldOptions.objects.get(grid_view=grid, field=text_field)
    assert field_options.default_value is None


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_invalid_field_type(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    text_field = data_fixture.create_text_field(table=table, name="Text")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                text_field.id: {
                    "default_value": {"field_type": "invalid_type", "value": "test"}
                }
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_400_BAD_REQUEST, response.json()
    response_json = response.json()
    assert response_json["error"] == "ERROR_REQUEST_BODY_VALIDATION"


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_missing_field_type(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    text_field = data_fixture.create_text_field(table=table, name="Text")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                text_field.id: {
                    "default_value": {"value": "test"}
                }  # missing field_type
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_400_BAD_REQUEST, response.json()
    response_json = response.json()
    assert response_json["error"] == "ERROR_REQUEST_BODY_VALIDATION"


@pytest.mark.django_db
def test_patch_grid_view_field_options_default_value_multiple_fields(
    api_client, data_fixture
):
    user, token = data_fixture.create_user_and_token()
    table = data_fixture.create_database_table(user=user)
    text_field = data_fixture.create_text_field(table=table, name="Text")
    number_field = data_fixture.create_number_field(
        table=table, name="Number", number_decimal_places=2
    )
    boolean_field = data_fixture.create_boolean_field(table=table, name="Boolean")
    grid = data_fixture.create_grid_view(table=table)

    url = reverse("api:database:views:field_options", kwargs={"view_id": grid.id})
    response = api_client.patch(
        url,
        {
            "field_options": {
                text_field.id: {
                    "default_value": {"field_type": "text", "value": "Multi Test"}
                },
                number_field.id: {
                    "default_value": {"field_type": "number", "value": "999.99"}
                },
                boolean_field.id: {
                    "default_value": {"field_type": "boolean", "value": False}
                },
            }
        },
        format="json",
        HTTP_AUTHORIZATION=f"JWT {token}",
    )
    assert response.status_code == HTTP_200_OK, response.json()
    response_json = response.json()
    assert response_json["field_options"][str(text_field.id)]["default_value"] == {
        "field_type": "text",
        "value": "Multi Test",
    }
    assert response_json["field_options"][str(number_field.id)]["default_value"] == {
        "field_type": "number",
        "value": "999.99",
    }
    assert response_json["field_options"][str(boolean_field.id)]["default_value"] == {
        "field_type": "boolean",
        "value": False,
    }

    text_opts = GridViewFieldOptions.objects.get(grid_view=grid, field=text_field)
    assert text_opts.default_value == {"field_type": "text", "value": "Multi Test"}
    number_opts = GridViewFieldOptions.objects.get(grid_view=grid, field=number_field)
    assert number_opts.default_value == {"field_type": "number", "value": "999.99"}
    boolean_opts = GridViewFieldOptions.objects.get(grid_view=grid, field=boolean_field)
    assert boolean_opts.default_value == {"field_type": "boolean", "value": False}
