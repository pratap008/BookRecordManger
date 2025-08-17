from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm
from django.db.models import Q
from django.core.paginator import Paginator

def book_list(request):
    q = request.GET.get('q', '').strip()
    books = Book.objects.all()

    if q:
        books = books.filter(
            Q(title__icontains=q) |
            Q(author__icontains=q) |
            Q(description__icontains=q)
        ) 

    paginator = Paginator(books, 3)
    page_no = request.GET.get("pages")
    page_obj = paginator.get_page(page_no)
    context = {
        'page_obj':page_obj,
        'q':q,
        'result_count':books.count()
    }
    return render(request, 'book_list.html', context)

def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'book_form.html', {'form':form})

def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_list')  # Redirect to book list after update
    else:
        form = BookForm(instance=book)  # Pre-fill form with existing data
    
    return render(request, 'book_update.html', {'form': form})


def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'book_delete.html', {'book':book})
