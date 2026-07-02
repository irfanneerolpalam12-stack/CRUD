from django.shortcuts import render
from django.shortcuts import render, redirect
from .forms import LibraryForm
from .models import Library
# Create your views here.



def book_create(request):
    if request.method == 'POST':
        form = LibraryForm(request.POST)
        if form.is_valid():
            form.save()   # <-- this actually stores the book in the database
            return redirect('books_list')
    else:
        form = LibraryForm()
    return render(request, 'book_create.html', {'form': form})




def book_list(request):
    books = Library.objects.all()
    return render(request, 'books_list.html', {'books': books})


def book_update(request, pk):
    book = Library.objects.get(pk=pk)
    if request.method == 'POST':
        form = LibraryForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('books_list')
    else:
        form = LibraryForm(instance=book)
    return render(request, 'book_update.html', {'form': form})


def book_delete(request, pk):
    book = Library.objects.get(pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('books_list')
    return render(request, 'book_delete.html', {'book': book})