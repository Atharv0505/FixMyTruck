from datetime import date, datetime

from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    BooleanField,
    SelectField,
    TextAreaField,
    DateField,
    TimeField,
)
from wtforms.validators import (
    DataRequired,
    Email,
    EqualTo,
    Length,
    ValidationError,
)

from .models import User


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(max=64)])
    password = PasswordField("Password", validators=[DataRequired()])
    remember = BooleanField("Remember Me")
    submit = SubmitField("Login")


class OwnerRegistrationForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(max=64)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField(
        "Password", validators=[DataRequired(), Length(min=6, max=128)]
    )
    confirm_password = PasswordField(
        "Confirm Password",
        validators=[DataRequired(), EqualTo("password", message="Passwords must match")],
    )
    submit = SubmitField("Register")

    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError("Username is already taken.")

    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError("Email is already registered.")


class ServiceCalculatorForm(FlaskForm):
    brand = SelectField("Truck Brand", coerce=int, validators=[DataRequired()])
    model = SelectField("Truck Model", coerce=int, choices=[], validators=[])
    service_type = SelectField("Service Type", coerce=int, validators=[])
    load_models = SubmitField("Load Models")
    calculate = SubmitField("Calculate")

    def validate(self, extra_validators=None):
        is_valid = super().validate(extra_validators=extra_validators)
        if not is_valid:
            return False

        # Conditional requirements:
        # - Load Models: only brand required (handled by DataRequired on brand)
        # - Calculate: brand + model + service_type required
        if self.calculate.data:
            ok = True
            if not self.model.data:
                self.model.errors.append("Please select a truck model.")
                ok = False
            if not self.service_type.data:
                self.service_type.errors.append("Please select a service type.")
                ok = False
            return ok

        return True


class AppointmentForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=100)])
    phone = StringField("Phone", validators=[DataRequired(), Length(max=20)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    brand = SelectField("Truck Brand", coerce=int, validators=[DataRequired()])
    model = SelectField("Truck Model", coerce=int, choices=[], validators=[])
    service_type = SelectField("Service Type", coerce=int, validators=[])
    preferred_date = DateField("Preferred Date", validators=[DataRequired()])
    preferred_time = TimeField("Preferred Time", validators=[DataRequired()])
    location = StringField("Service Location", validators=[DataRequired(), Length(max=255)])
    notes = TextAreaField("Notes")
    load_models = SubmitField("Load Models")
    submit = SubmitField("Book Appointment")

    def validate(self, extra_validators=None):
        is_valid = super().validate(extra_validators=extra_validators)
        if not is_valid:
            return False

        # When booking, ensure model and service are selected and the combined
        # date/time is not in the past.
        if self.submit.data:
            ok = True
            if not self.model.data:
                self.model.errors.append("Please select a truck model.")
                ok = False
            if not self.service_type.data:
                self.service_type.errors.append("Please select a service type.")
                ok = False

            # Combined datetime must not be in the past
            if self.preferred_date.data and self.preferred_time.data:
                preferred_dt = datetime.combine(
                    self.preferred_date.data, self.preferred_time.data
                )
                if preferred_dt < datetime.now():
                    self.preferred_date.errors.append(
                        "Preferred date and time cannot be in the past."
                    )
                    ok = False

            return ok

        return True


class UserManagementForm(FlaskForm):
    is_active = BooleanField("Active")
    role = SelectField(
        "Role",
        choices=[("owner", "Owner"), ("staff", "Staff"), ("admin", "Admin")],
        validators=[DataRequired()],
    )
    submit = SubmitField("Update User")


class StatusUpdateForm(FlaskForm):
    status = SelectField(
        "Status",
        choices=[
            ("Pending", "Pending"),
            ("Accepted", "Accepted"),
            ("In Progress", "In Progress"),
            ("Completed", "Completed"),
            ("Cancelled", "Cancelled"),
        ],
        validators=[DataRequired()],
    )
    staff_remark = TextAreaField("Service Remark / Notes")
    submit = SubmitField("Update Status")


# --- NEW FORM ADDED FOR PDF REPORT GENERATION ---
class DateReportForm(FlaskForm):
    start_date = DateField('Start Date', format='%Y-%m-%d', validators=[DataRequired()])
    end_date = DateField('End Date', format='%Y-%m-%d', validators=[DataRequired()])
    submit = SubmitField('Generate PDF Report')