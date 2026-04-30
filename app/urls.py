from django.urls import path,include
from .views import BookApiView, BookModelViewSet
from rest_framework.routers import DefaultRouter
router= DefaultRouter()
router.register('books',BookModelViewSet)

urlpatterns = [
    path('book-api/',BookApiView.as_view()),
    path('',include(router.urls))
]

# GET api/books       --> retreive all books
# GET api/books/id    --> retreive the specified book
# POST api/books      --> add the specified book
# PUT api/books/id    --> update the specified book
# DELETE api/books/id --> Delete the specified book