from django.shortcuts import render, redirect
from store.models import AboutUs, ContactUs

def index(request):
    return render(request, 'index.html')

def aboutus(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        
        # Get existing AboutUs or create new one
        about_data = AboutUs.objects.first()
        if about_data:
            # Update existing
            about_data.title = title
            about_data.description = description
            if image:
                about_data.image = image
            about_data.save()
        else:
            # Create new
            about_data = AboutUs.objects.create(
                title=title,
                description=description,
                image=image
            )
        return redirect('aboutus')
    
    about_data = AboutUs.objects.first()  # Get the first (or only) AboutUs entry
    return render(request, 'aboutus.html', {'about': about_data})

def contactus(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        ContactUs.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        return redirect('contactus')
    
    contacts = ContactUs.objects.all()
    return render(request, 'contactus.html', {'contacts': contacts})