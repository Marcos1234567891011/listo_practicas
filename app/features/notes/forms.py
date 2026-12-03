from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length


class NoteForm(FlaskForm):
    class Meta:
        locales = ["es"] # mensajes de error en español
        
    text = StringField("Nota", validators=[DataRequired(), Length(max=200)])
    submit = SubmitField("Añadir")