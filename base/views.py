from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact

def contactview(request):
    if request.method == "POST":
        print('post')
        name = request.POST.get('name')
        email = request.POST.get('email')
        content = request.POST.get('content')
        number = request.POST.get('number', '')
        print(name,email,number,content)
        
        if not name:
            messages.error(request, "Please enter your name!")
            return render(request, 'home.html')
        
        if not email:
            messages.error(request, "Please enter your mail!")
            return render(request, 'home.html')
        
        if not content:
            messages.error(request, "please write your purpose!")
            return render(request, 'home.html')
        
        if len(number) != 10:
            messages.error(request, "Please please write your phone number!")
            return render(request, 'home.html')
        
        data = Contact(name=name, email=email, content=content, number=number)
        data.save()
        messages.success(request, "Your message has been sent successfully!")
        print('data has been save to db')
        # 'home' should be the name defined in your urls.py

    # Handle cases where request is not POST
    return render(request, 'home.html')