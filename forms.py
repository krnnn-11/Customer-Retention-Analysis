from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, FloatField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange

class ChurnForm(FlaskForm):
    CreditScore = IntegerField("Credit Score", validators=[DataRequired(), NumberRange(min=0)])
    Geography = SelectField("Geography", choices=[('France', 'France'), ('Germany', 'Germany'), ('Spain', 'Spain')])
    Gender = SelectField("Gender", choices=[('Male', 'Male'), ('Female', 'Female')])
    Age = IntegerField("Age", validators=[DataRequired(), NumberRange(min=18)])
    Tenure = IntegerField("Tenure", validators=[DataRequired(), NumberRange(min=0)])
    Balance = FloatField("Balance", validators=[DataRequired()])
    NumOfProducts = IntegerField("Number of Products", validators=[DataRequired()])
    HasCrCard = SelectField("Has Credit Card", choices=[(1, "Yes"), (0, "No")], coerce=int)
    IsActiveMember = SelectField("Is Active Member", choices=[(1, "Yes"), (0, "No")], coerce=int)
    EstimatedSalary = FloatField("Estimated Salary", validators=[DataRequired()])
    
    submit = SubmitField("Predict")
