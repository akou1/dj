from django.shortcuts import render
from django.http import HttpResponse
from .calcccp import cal

# Create your views here.
def inde(request):
    result= None

    if request.method=='POST':
     username = request.POST.get('username')
     if username :
            username=int(username)
            result = cal(username)
            print(result)
       
       

    return render(request,'forme/index.html' , {'cle' : result})