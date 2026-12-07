from decimal import Decimal

from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, MultipleFileField
from wtforms import DecimalField, SelectField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length, NumberRange, Optional, ValidationError


def max_decimal_places(max_places=2):
    def validate(form, field):
        value = field.data
        if value is not None and value.as_tuple().exponent < -max_places:
            raise ValidationError(f"Maximum {max_places} decimal places allowed.")

    return validate


class ProductForm(FlaskForm):
    status = SelectField(
        "Status",
        choices=[
            ("draft", "Draft"),
            ("active", "Active"),
            ("archived", "Archived"),
        ],
        validators=[DataRequired()],
    )

    name = StringField(
        "Name",
        validators=[
            DataRequired(),
            Length(min=1, max=255),
        ],
        filters=[lambda value: value.strip() if value else value],
    )

    sku = StringField(
        "SKU",
        validators=[
            DataRequired(),
            Length(min=1, max=25),
        ],
        filters=[lambda value: value.strip() if value else value],
    )

    description = TextAreaField(
        "Description",
        validators=[
            Optional(),
            Length(max=10_000),
        ],
        filters=[lambda value: value.strip() if value else value],
    )

    price = DecimalField(
        "Price",
        places=2,
        rounding=None,
        render_kw={"step": "0.01", "min": "0"},
        validators=[
            DataRequired(),
            NumberRange(min=Decimal("0")),
            max_decimal_places(2),
        ],
    )

    rental_price = DecimalField(
        "Rental Price",
        places=2,
        rounding=None,
        render_kw={"step": "0.01", "min": "0"},
        validators=[
            DataRequired(),
            NumberRange(min=Decimal("0")),
            max_decimal_places(2),
        ],
    )

    rental_compare_at_price = DecimalField(
        "Rental Compare-at Price",
        places=2,
        rounding=None,
        render_kw={"step": "0.01", "min": "0"},
        validators=[
            Optional(),
            NumberRange(min=Decimal("0")),
            max_decimal_places(2),
        ],
    )

    images = MultipleFileField(
        "Product Images",
        validators=[
            Optional(),
            FileAllowed(
                ["jpg", "jpeg", "png", "webp"],
                "Only JPG, PNG, and WEBP images are allowed.",
            ),
        ],
    )

    submit = SubmitField("Save Product")
