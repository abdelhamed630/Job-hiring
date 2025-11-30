from django import forms
import django_filters
from .models import Apply, job

class ApplyForm(forms.ModelForm):
    class Meta:
        model = Apply
        fields = ['name', 'email', 'website', 'cv', 'cover_letter']
        

class JobForm(forms.ModelForm):
    class Meta:
        model = job
        fields = "__all__"
        exclude = ['user', 'slug', 'published_at']
        
        
class ProductFilter(django_filters.FilterSet):
    description = django_filters.CharFilter(lookup_expr='icontains')
    title= django_filters.CharFilter(lookup_expr='icontains')
    class Meta:
  
      model = job
      fields = ['title', 'experience', 'catagrey','job_type','description']
        