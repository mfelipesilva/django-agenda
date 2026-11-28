from django.shortcuts import render
from contact.forms import ContactForm

# A função que utilizar render é utilizada para
# renderizar um template

def create(request):
    if request.method == 'POST':
        context = {
            'form': ContactForm(request.POST)
        }

        return render(
            request,
            'contact/create.html',
            context
        )
    
    context = {
        'form': ContactForm()
    }

    return render(
        request,
        'contact/create.html',
        context
    )