from django.shortcuts import render, redirect
from . import forms
from django.contrib import messages

# Create your views here.
def add_alumni_page(request):
    if request.method == 'POST':
        form = forms.AddAlumniForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Alumni added successfully!")
                return redirect('adminHome')
            except Exception as e:
                form.add_error(None, str(e))
    else:
        form = forms.AddAlumniForm()
    return render(request, 'addAlumni.html', {'form': form})