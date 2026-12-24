from django import forms
class DemoForm(forms.Form):
    signal_a = forms.FloatField(min_value=0, max_value=1, initial=.2, help_text='Synthetic feature between 0 and 1')
    signal_b = forms.FloatField(min_value=0, max_value=1, initial=.3, help_text='Synthetic feature between 0 and 1')
    signal_c = forms.FloatField(min_value=0, max_value=1, initial=.4, help_text='Synthetic feature between 0 and 1')
