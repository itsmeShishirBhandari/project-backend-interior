from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProjectViewSet,
    BlogPostViewSet,
    ServiceViewSet,
    CategoryViewSet,
    TeamMemberViewSet,
    FAQViewSet,
    GalleryItemViewSet, 
    EnquiryCreateView,
    GlobalSettingsView,
    HomePageContentView,
    AboutPageContentView,
)

router = DefaultRouter()

router.register(r'projects', ProjectViewSet, basename='project')
router.register(r'blog-posts', BlogPostViewSet, basename='blogpost')
router.register(r'services', ServiceViewSet, basename='service')
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'team-members', TeamMemberViewSet, basename='teammember')
router.register(r'faqs', FAQViewSet, basename='faq')
router.register(r'gallery-items', GalleryItemViewSet, basename='galleryitem')


urlpatterns = [
    path('', include(router.urls)),
    path('enquiries/', EnquiryCreateView.as_view(), name='enquiry-create'),
    path('settings/global/', GlobalSettingsView.as_view(), name='global-settings'),
    path('pages/home/', HomePageContentView.as_view(), name='home-page-content'),
    path('pages/about/', AboutPageContentView.as_view(), name='about-page-content'),
]