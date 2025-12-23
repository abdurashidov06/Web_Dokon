from django import forms
from account.models import CustomUser


class UserCreateForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password']
        widgets = {
            'password': forms.PasswordInput()
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if CustomUser.objects.filter(email=email).exists():
            raise forms.ValidationError("Bu email allaqachon mavjud")
        return email

    # def clean_image(self):
    #     image = self.cleaned_data.get('image')
    #     if image and image.size > 2 * 1024 * 1024:
    #         raise forms.ValidationError("Rasm 2MB dan kichik bo‘lishi kerak")
    #     return image

    def save(self, commit=True):
        data = self.cleaned_data
        user = CustomUser.objects.create_user(
            username=data['username'],
            email=data['email'],
            password=data['password'],
        )
        if data.get('image'):
            user.image = data['image']
            user.save()
        return user

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

class LoginForm(forms.Form):
    user=forms.CharField()
    password=forms.CharField(widget=forms.PasswordInput())