from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from project import settings
from .models import info
from django.core.mail import send_mail
@login_required
def contact_view(request):
    info_data = info.objects.first() 
    if request.method == 'POST':
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        email = request.POST.get('email')

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [email],  
        )
    
    context = {'info': info_data}
    return render(request, 'contact/contact.html', context)
