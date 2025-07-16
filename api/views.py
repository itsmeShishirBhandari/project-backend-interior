from rest_framework import viewsets, generics, status
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import *
from .serializers import *

# ==============================================================================
#  VIEWSETS FOR CORE CONTENT
# ==============================================================================

class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.select_related('category').all()
    filter_backends = [DjangoFilterBackend]
    filterset_fields = {'category__slug': ['exact']}

    def get_serializer_class(self):
        if self.action == 'list':
            return ProjectListSerializer
        return ProjectDetailSerializer

    def get_serializer_context(self):
        return {'request': self.request}

class BlogPostViewSet(viewsets.ReadOnlyModelViewSet):
    # Eager load the category and any related images to optimize queries
    queryset = BlogPost.objects.select_related('category').prefetch_related('images').all()
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend]
    filterset_fields = {'category__slug': ['exact']}

    def get_serializer_class(self):
        if self.action == 'list':
            return BlogPostListSerializer
        return BlogPostDetailSerializer

    def get_serializer_context(self):
        return {'request': self.request}

class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Service.objects.all()
    lookup_field = 'slug'

    def get_serializer_class(self):
        if self.action == 'list':
            return ServiceListSerializer
        return ServiceDetailSerializer

    def get_serializer_context(self):
        return {'request': self.request}

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'

class TeamMemberViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    
    def get_serializer_context(self):
        return {'request': self.request}

class FAQViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = FAQSerializer
    queryset = FAQ.objects.filter(is_active=True)

# --- NEW: ViewSet for the GalleryItem model ---
class GalleryItemViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Provides a read-only API endpoint for listing GalleryItem objects.
    Supports filtering by category slug.
    """
    serializer_class = GalleryItemSerializer
    queryset = GalleryItem.objects.select_related('category').all()
    filter_backends = [DjangoFilterBackend]
    filterset_fields = {'category__slug': ['exact']}

    def get_serializer_context(self):
        return {'request': self.request}


# ==============================================================================
#  GENERIC VIEWS FOR USER INTERACTION
# ==============================================================================

class EnquiryCreateView(generics.CreateAPIView):
    queryset = Enquiry.objects.all()
    serializer_class = EnquirySerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            {"message": "Enquiry submitted successfully. We will get back to you shortly."},
            status=status.HTTP_201_CREATED,
            headers=headers
        )

# ==============================================================================
#  SINGLETON PAGE CONTENT VIEWS
# ==============================================================================

class GlobalSettingsView(generics.RetrieveAPIView):
    serializer_class = GlobalSettingsSerializer
    
    def get_object(self):
        return GlobalSettings.get_solo()

    def get_serializer_context(self):
        return {'request': self.request}

class HomePageContentView(generics.RetrieveAPIView):
    serializer_class = HomePageContentSerializer

    def get_object(self):
        home_content = HomePageContent.get_solo()

        # Annotate the object with related querysets needed by the serializer
        home_content.featured_services = Service.objects.all()[:3]
        home_content.featured_projects = Project.objects.select_related('category')[:6]
        home_content.featured_testimonials = ProjectTestimonial.objects.select_related('project', 'project__category')[:3]
        home_content.recent_blog_posts = BlogPost.objects.select_related('category')[:3]
        
        return home_content
    
    def get_serializer_context(self):
        return {'request': self.request}

class AboutPageContentView(generics.RetrieveAPIView):
    serializer_class = AboutPageContentSerializer

    def get_object(self):
        about_content = AboutPageContent.get_solo()
        # Attach team members to be serialized with the about page content
        about_content.team_members = TeamMember.objects.all()
        return about_content

    def get_serializer_context(self):
        return {'request': self.request}