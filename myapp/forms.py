from django import forms

class ForgetPasswordForm(forms.Form):
    username = forms.CharField(max_length=150, label="Username")
    new_password = forms.CharField(widget=forms.PasswordInput(), label="New Password")
    confirm_password = forms.CharField(widget=forms.PasswordInput(), label="Confirm Password")
    phone = forms.CharField(max_length=15, label="Registered Mobile Number")
    otp = forms.CharField(max_length=6, label="OTP")
