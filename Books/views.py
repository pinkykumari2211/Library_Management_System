from .mock_data import BOOKS
from django.http import HttpResponse
from django.shortcuts import render


def home_view(request):
    query = request.GET.get('search')
    if query:
        book_list = [book for book in BOOKS if query.lower() in book['title'].lower()]
    else:
        book_list = BOOKS

    context = {
        'books': book_list
    }
    return render(request, 'home.html', context)


def details_view(request, book_id):
    selected_book = next((item for item in BOOKS if item.get('id') == book_id), None)

    if selected_book is None:
        return render(request, 'details.html', {'error': 'Book not found.'})

    return render(request, 'details.html', {'book': selected_book})

def about_view(request):
    return render(request, 'about.html')


def contact_view(request):
    return render(request, 'contact.html')