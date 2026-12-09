from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

User = get_user_model()


class SiteAuthenticationForm(AuthenticationForm):
    """Sayt dizayniga mos login formasi."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].label = "Foydalanuvchi nomi"
        self.fields["username"].widget.attrs.update({
            "class": "auth-input",
            "placeholder": "Foydalanuvchi nomingiz",
            "autocomplete": "username",
            "autofocus": True,
        })
        self.fields["password"].label = "Parol"
        self.fields["password"].widget.attrs.update({
            "class": "auth-input",
            "placeholder": "Parolingiz",
            "autocomplete": "current-password",
        })


class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username",)
        labels = {"username": "Foydalanuvchi nomi"}
        widgets = {
            "username": forms.TextInput(attrs={
                "class": "auth-input",
                "placeholder": "Foydalanuvchi nomi",
                "autocomplete": "username",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].label = "Parol"
        self.fields["password1"].widget.attrs.update({
            "class": "auth-input",
            "placeholder": "Kamida 8 ta belgi",
            "autocomplete": "new-password",
        })
        self.fields["password2"].label = "Parolni takrorlang"
        self.fields["username"].help_text = (
            "Lotin harflari, raqam va @ . + - _ belgilaridan foydalaning."
        )
        self.fields["password1"].help_text = (
            "Parol kamida 8 ta belgidan iborat bo'lsin. Oddiy yoki faqat raqamli parol ishlatmang."
        )
        self.fields["password2"].help_text = "Tasdiqlash uchun parolni yana bir marta kiriting."
        self.fields["password2"].widget.attrs.update({
            "class": "auth-input",
            "placeholder": "Parolni qayta kiriting",
            "autocomplete": "new-password",
        })
