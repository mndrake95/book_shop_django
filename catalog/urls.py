from django.urls import path, include
from rest_framework.routers import DefaultRouter
from catalog.views import AuthorViewSet, GenreViewSet, BookViewSet

router = DefaultRouter()
router.register(r'authors', AuthorViewSet)
router.register(r'genres', GenreViewSet)
router.register(r'books', BookViewSet)

urlpatterns = [
    path('', include(router.urls)),
]