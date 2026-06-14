from django.shortcuts import render

# Create your views here.

def condition(request):
    d={'name':'Prakash','age':24}
    return render(request,'condition.html',d)