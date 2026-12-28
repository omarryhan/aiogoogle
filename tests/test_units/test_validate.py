import pytest

from aiogoogle.excs import ValidationError


# TODO: Test additionalParameters P.S it's tricky as it's not in compliance with jsonschema3


def test_aiogoogle_compiles_discovery_re_pattern(create_api):
    pass


def test_validates_url_path_params(create_api):
    calendar = create_api("calendar", "v3")
    assert calendar.acl.insert(calendarId="string", validate=True)

    with pytest.raises(ValidationError):
        calendar.acl.insert(calendarId=1, validate=True)
    with pytest.raises(ValidationError):
        calendar.acl.insert(calendarId=None, validate=True)
    with pytest.raises(ValidationError):
        calendar.acl.insert(calendarId=True, validate=True)
    with pytest.raises(ValidationError):
        calendar.acl.insert(calendarId=["asdasd"], validate=True)


def test_validates_url_query_params(create_api):
    youtube = create_api("youtube", "v3")
    youtube.videos.list(part="snippet", validate=True)

    with pytest.raises(ValidationError):
        youtube.videos.list(part=0.8, validate=True)
    with pytest.raises(ValidationError):
        youtube.videos.list(part=False, validate=True)
    with pytest.raises(ValidationError):
        youtube.videos.list(part=1, validate=True)


def test_validates_required_query_params_and_query_params(create_api):
    '''
    Fixes this: https://github.com/omarryhan/aiogoogle/pull/57
    '''
    drive = create_api("drive", "v3")
    drive.files.export(fileId="test", mimeType="test", validate=True)


def test_validates_body_data(create_api):
    youtube = create_api("youtube", "v3")
    youtube.videos.insert(
        autoLevels=True,
        part="snippet",
        data=dict(ageGating=dict(alcoholContent=True)),
        validate=True,
    )

    with pytest.raises(ValidationError):
        youtube.videos.insert(autoLevels=True, part="snippet", data=1.82, validate=True)


def test_validates_body_json(create_api):
    youtube = create_api("youtube", "v3")
    youtube.videos.insert(
        autoLevels=True,
        part="snippet",
        json=dict(ageGating=dict(alcoholContent=True)),
        validate=True,
    )


def test_validates_body_json_2(create_api):
    youtube = create_api("youtube", "v3")
    with pytest.raises(ValidationError):
        youtube.videos.insert(
            autoLevels=True, part="snippet", json=False, validate=True
        )


def test_validates_body_json_3(create_api):
    youtube = create_api("youtube", "v3")
    with pytest.raises(ValidationError):
        youtube.videos.insert(
            autoLevels=True,
            part="snippet",
            json=dict(ageGating=dict(alcoholContent="asdasdasdasd")),
            validate=True,
        )


def test_validates_body_json_4(create_api):
    youtube = create_api("youtube", "v3")
    with pytest.raises(ValidationError):
        youtube.videos.insert(
            autoLevels=True,
            part="snippet",
            json=dict(ageGating=dict(alcoholContent={"asdasdkj": "asdads"})),
            validate=True,
        )


def test_validates_body_json_5(create_api):
    youtube = create_api("youtube", "v3")
    youtube.videos.insert(autoLevels=True, part="snippet", json=None, validate=True)


def test_validates_body_json_6(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.get(calendarId="asdasd", validate=True)


def test_validates_body_json_7(create_api):
    calendar = create_api("calendar", "v3")
    with pytest.raises(ValidationError):
        calendar.calendarList.get(calendarId=True, validate=True)


def test_validates_body_json_8(create_api):
    calendar = create_api("calendar", "v3")
    with pytest.raises(ValidationError):
        calendar.calendarList.get(calendarId=123, validate=True)


def test_validates_body_json_9(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.raises(ValidationError):
        calendar.calendarList.list(json="asdasd", validate=True)


def test_validates_body_json_10(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.raises(ValidationError):
        calendar.calendarList.list(json=[], validate=True)


def test_validates_body_json_11(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    calendar.calendarList.list(json={}, validate=True)


def test_validates_body_json_12(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.raises(ValidationError):
        calendar.calendarList.list(validate=True, json={"items": {}})


def test_validates_body_json_13(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    calendar.calendarList.list(validate=True, json={"items": [{"accessRole": "a_valid_access_role"}]})


def test_validates_body_json_14(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.raises(ValidationError):
        calendar.calendarList.list(validate=True, json={"items": [{"accessRole": 1}]})


def test_validates_body_json_15(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.warns(UserWarning, match="this_isnt_supposed_to_be_here"):
        calendar.calendarList.list(
            validate=True,
            json={
                "items": [
                    {"accessRole": "a_valid_access_role"},
                    {"this_isnt_supposed_to_be_here": True},
                ]
            }
        )


def test_validates_body_json_16(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.warns(UserWarning, match="this_isnt_supposed_to_be_here"):
        calendar.calendarList.list(
            validate=True,
            json={
                "items": [
                    {"accessRole": "a_valid_access_role"},
                    {"this_isnt_supposed_to_be_here": "asdasdasd"},
                ]
            }
        )


def test_validates_body_json_17(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.warns(UserWarning, match="this_isnt_supposed_to_be_here"):
        calendar.calendarList.list(
            validate=True,
            json={"items": [{"this_isnt_supposed_to_be_here": True}]}
        )


def test_validates_body_json_18(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.warns(UserWarning, match="this_isnt_supposed_to_be_here"):
        calendar.calendarList.list(
            validate=True,
            json={"items": [{"this_isnt_supposed_to_be_here": "asdasdasd"}]}
        )


def test_validates_body_json_19(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.warns(UserWarning, match="this_isnt_supposed_to_be_here"):
        with pytest.raises(ValidationError):
            calendar.calendarList.list(
                validate=True,
                json={
                    "items": [{"accessRole": 1, "this_isnt_supposed_to_be_here": 123}]
                }
            )


def test_validates_body_json_20(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.warns(UserWarning, match="this_isnt_supposed_to_be_here"):
        with pytest.raises(ValidationError):
            calendar.calendarList.list(
                validate=True,
                json={
                    "items": [
                        {"accessRole": 1, "this_isnt_supposed_to_be_here": "asdsda"}
                    ]
                }
            )


def test_validates_body_json_21(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    calendar.calendarList.list(
        validate=True,
        json={
            "etag": "asd",
            "items": [
                {
                    "accessRole": "asdasd",
                    "defaultReminders": [
                        {"method": "asd", "minutes": 1},
                        {"method": "asd", "minutes": 1},
                    ],
                }
            ],
        }
    )


def test_validates_body_json_22(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.raises(ValidationError):
        calendar.calendarList.list(
            validate=True,
            json={
                "etag": "asd",
                "items": [
                    {
                        "accessRole": "asdasd",
                        "defaultReminders": [
                            {"method": "asd", "minutes": "123"},
                            {"method": "asd", "minutes": 1},
                        ],
                    }
                ],
            }
        )


def test_validates_body_json_23(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.raises(ValidationError):
        calendar.calendarList.list(
            validate=True,
            json={
                "etag": "asd",
                "items": [
                    {
                        "accessRole": "asdasd",
                        "defaultReminders": [
                            {"method": "asd", "minutes": 1},
                            {"method": "asd", "minutes": 1},
                            "asd",
                        ],
                    }
                ],
            }
        )


def test_validates_body_json_24(create_api):
    calendar = create_api("calendar", "v3")
    calendar.calendarList.list(validate=True)
    calendar.calendarList.list._method_specs[
        "request"
    ] = calendar.calendarList.list._method_specs[
        "response"
    ]  # Testing arrays and objects
    with pytest.raises(ValidationError):
        calendar.calendarList.list(
            validate=True,
            json={
                "etag": "asd",
                "items": [
                    {
                        "accessRole": 3,
                        "defaultReminders": [
                            {"method": "asd", "minutes": 1},
                            {"method": "asd", "minutes": 1},
                        ],
                    }
                ],
            }
        )


def test_validates_enums(create_api):
    sheets = create_api("sheets", "v4")
    sheets.spreadsheets.values.get(
        spreadsheetId="some_spreadsheet_id",
        range="some:range",
        majorDimension="ROWS",
        validate=True
    )


def test_validates_enums2(create_api):
    sheets = create_api("sheets", "v4")
    with pytest.raises(ValidationError):
        sheets.spreadsheets.values.get(
            spreadsheetId="some_spreadsheet_id",
            range="some:range",
            majorDimension="NOT_A_VALID_OPTION",
            validate=True
        )


def test_validates_repeated(create_api):
    sheets = create_api("sheets", "v4")
    sheets.spreadsheets.values.batchGet(
        spreadsheetId="IRRELEVANT",
        ranges=['one', 'two'],
        validate=True
    )

    sheets.spreadsheets.values.batchGet(
        spreadsheetId="IRRELEVANT",
        ranges=('one', 'two'),
        validate=True
    )

    sheets.spreadsheets.values.batchGet(
        spreadsheetId="IRRELEVANT",
        ranges=set(['one', 'two']),
        validate=True
    )

    sheets.spreadsheets.values.batchGet(
        spreadsheetId="IRRELEVANT",
        ranges='one',
        validate=True
    )

    with pytest.raises(ValidationError):
        sheets.spreadsheets.values.batchGet(
            spreadsheetId="IRRELEVANT",
            ranges=1,
            validate=True
        )

    with pytest.raises(ValidationError):
        sheets.spreadsheets.values.batchGet(
            spreadsheetId="IRRELEVANT",
            ranges=[132, 'valid'],  # Only first item is invalid
            validate=True
        )


def test_date_validator():
    from aiogoogle.validate import date_validator

    date_validator("2024-01-31")

    with pytest.raises(ValidationError):
        date_validator("not-a-date")

    with pytest.raises(ValidationError):
        date_validator("2024-13-01")


def test_datetime_validator():
    from aiogoogle.validate import datetime_validator

    datetime_validator("2024-01-31T12:34:56")
    datetime_validator("2024-01-31T12:34:56Z")
    datetime_validator("2024-01-31T12:34:56.123456Z")
    datetime_validator("2024-01-31T12:34:56+02:00")

    with pytest.raises(ValidationError):
        datetime_validator("not-a-datetime")

    with pytest.raises(ValidationError):
        datetime_validator("2024-01-31T25:00:00Z")


@pytest.mark.parametrize(
    "format_name, value",
    [
        ("int32", -(2**31)),
        ("int32", 2**31 - 1),
        ("int64", str(-(2**63))),
        ("int64", str(2**63 - 1)),
        ("uint64", "0"),
        ("uint64", str(2**64 - 1)),
    ],
)
def test_integer_format_valid_boundaries(format_name, value):
    from aiogoogle.validate import validate

    schema_type = "integer" if format_name == "int32" else "string"
    validate(value, {"type": schema_type, "format": format_name})


@pytest.mark.parametrize(
    "format_name, value",
    [
        ("int32", -(2**31) - 1),
        ("int32", 2**31),
        ("int64", str(-(2**63) - 1)),
        ("int64", str(2**63)),
        ("uint64", "-1"),
        ("uint64", str(2**64)),
    ],
)
def test_integer_format_rejects_out_of_range_values(format_name, value):
    from aiogoogle.validate import validate

    schema_type = "integer" if format_name == "int32" else "string"
    with pytest.raises(ValidationError):
        validate(value, {"type": schema_type, "format": format_name})
