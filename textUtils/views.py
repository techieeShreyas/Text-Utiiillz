# I have created this file - Shreyas
from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    # return HttpResponse("<h1>Hello Bajju bhai.</h1>")
    params = {'name': 'Shreyas', 'goal': 'Billionaire', 'desire': 'Private Jets'}
    return render(request, "index.html", params)

def about(request):
    return HttpResponse('''<h1>About Bajju Bhai.</h1>  <br> <button><a href="http://127.0.0.1:8000/">Back</a></button>''')

def google(request):
    return HttpResponse("<a href='https://www.google.com/'>Google</a>")

# def removepunc(request):
#     djtext = request.GET.get('text', 'default')
#     return HttpResponse(djtext)

# def capfirst(request):
#     return HttpResponse("capitalize first")

# def newlineremover(request):
#     return HttpResponse("newline remove first")

# def spaceremover(request):
#     return HttpResponse("REMOVE spaces")

# def charcount(request):
#     return HttpResponse("Characters count")

def analyze(request):

    # Get Text:
    djtext = request.POST.get('text', 'default')
    chkbox = request.POST.get('removepunc', 'off')
    capfirst = request.POST.get('capfirst', 'off')
    newlineremover = request.POST.get('newlineremover', 'off')
    spaceremover = request.POST.get('spaceremover', 'off')
    charcount = request.POST.get('charcount', 'off')

    
    # Variables:
    purpose=""
    analyzed = ""
    oldtext=djtext
    punctuations = '''!()-[]{};:'",<>./?@#$%^&*_~'''
    
    #conditions:
    if chkbox == 'on':
        purpose="Remove Punctuations"
        for char in djtext:
            if char not in punctuations:
                analyzed+=char
        djtext = analyzed
        analyzed = ""

    if capfirst == 'on':
        purpose="Capitalize First"
        for char in djtext:
            analyzed += char.upper()
        djtext = analyzed
        analyzed = ""

    if newlineremover == 'on':
        purpose = "Newline Remover"
        for char in djtext:
            if char != '\n' and char!='\r':
                analyzed+=char
            else:
                analyzed+=" "
        djtext = analyzed
        analyzed = ""

    if spaceremover=="on":
        purpose="Space Remover"
        for char in djtext:
            if char !=' ':
                analyzed+=char
        djtext = analyzed
        analyzed = ""

    if charcount == "on":
        purpose = "Characters Count"
        count=0
        for char in djtext:
            count+=1
        analyzed=count
        djtext = analyzed
        analyzed = ""

    # else:
    #     return HttpResponse('Error')
    
    params={'purpose': purpose, "analyzed_text": djtext, "old": oldtext}
    print(oldtext)
    print(djtext)
    return render(request, "analyze.html", params)

def contact(request):
    return render(request, "contact.html")