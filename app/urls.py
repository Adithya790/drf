from django.urls import path,include
from .views import BookApiView, BookModelViewSet, UserViewset, PermissionDemoViewsets, TaskViewSet
from rest_framework.routers import DefaultRouter
router= DefaultRouter()
router.register('books',BookModelViewSet)
router.register('auth',UserViewset,basename='auth')
router.register('demo',PermissionDemoViewsets, basename='demo')
router.register('tasks',TaskViewSet,basename='tasks')
urlpatterns = [
    path('book-api/',BookApiView.as_view()),
    path('',include(router.urls))
]

# GET api/books       --> retreive all books
# GET api/books/id    --> retreive the specified book
# POST api/books      --> add the specified book
# PUT api/books/id    --> update the specified book
# DELETE api/books/id --> Delete the specified book

# Authentication api's
# http://127.0.0.1:8000/api/auth