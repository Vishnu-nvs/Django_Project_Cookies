from django.shortcuts import render

# Create your views here.
def create_cookie(request):
    response=render(request,'create_cookie.html')
    response.set_cookie(key='name',value='Vishnuvs',max_age=36)
    return response

def get_cookie(request):
    name=request.COOKIES.get('name')
    return render(request,'get_cookie.html',{'name':name})

def delete_cookie(request):
    response=render(request,'delete_cookie.html')
    response.delete_cookie('name')
    return response