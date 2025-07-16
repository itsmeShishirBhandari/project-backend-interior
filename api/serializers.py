from rest_framework import serializers
from .models import *

# ==============================================================================
#  HELPER FUNCTION FOR ABSOLUTE URLs
# ==============================================================================

def get_full_url(request, image_field):
    """Helper to build a full absolute URL for an ImageField."""
    if image_field and hasattr(image_field, 'url'):
        return request.build_absolute_uri(image_field.url)
    return None

# ==============================================================================
#  CORE SHARED SERIALIZERS
# ==============================================================================

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']

# ==============================================================================
#  PROJECT SERIALIZERS
# ==============================================================================

class ProjectImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProjectImage
        fields = ['id', 'image_url', 'caption']

    def get_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.image)

class ProjectTestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectTestimonial
        fields = ['id', 'text', 'author', 'rating']

class ProjectListSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    cover_image_url = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ['id', 'title', 'category', 'location', 'cover_image_url', 'description']

    def get_cover_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.cover_image)

class ProjectDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    gallery = ProjectImageSerializer(many=True, read_only=True)
    testimonial = ProjectTestimonialSerializer(read_only=True)
    cover_image_url = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            'id', 'title', 'category', 'location', 'date', 'cover_image_url',
            'description', 'client', 'area', 'duration', 'budget', 'rating',
            'challenge', 'solution', 'features', 'gallery', 'testimonial'
        ]
    
    def get_cover_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.cover_image)

# ==============================================================================
#  BLOG POST SERIALIZERS
# ==============================================================================

# --- NEW: Serializer for individual blog post images ---
class BlogPostImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    class Meta:
        model = BlogPostImage
        fields = ['id', 'image_url', 'caption']

    def get_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.image)


class BlogPostListSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    cover_image_url = serializers.SerializerMethodField()
    author_details = serializers.SerializerMethodField() 

    class Meta:
        model = BlogPost
        fields = [
            'id', 'title', 'slug', 'category', 'excerpt', 'author', 'author_details',
            'date', 'cover_image_url'
        ]

    def get_cover_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.cover_image)

    def get_author_details(self, obj):
        return {'name': obj.author}

class BlogPostDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    cover_image_url = serializers.SerializerMethodField()
    # --- UPDATED: Add related images to the detail view ---
    images = BlogPostImageSerializer(many=True, read_only=True) 

    class Meta:
        model = BlogPost
        fields = [
            'id', 'title', 'slug', 'category', 'excerpt', 'author', 'date',
            'cover_image_url', 'content', 'tags', 'images' # <-- Add 'images'
        ]
    
    def get_cover_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.cover_image)


# ==============================================================================
#  SERVICE SERIALIZERS
# ==============================================================================

class ServiceBenefitSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceBenefit
        fields = ['id', 'benefit']

class ServiceProcessStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceProcessStep
        fields = ['id', 'step_number', 'title', 'description']
        
class ServiceFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceFAQ
        fields = ['id', 'question', 'answer']

class ServiceListSerializer(serializers.ModelSerializer):
    cover_image_url = serializers.SerializerMethodField()

    class Meta:
        model = Service
        fields = ['id', 'title', 'slug', 'icon_name', 'description', 'cover_image_url']

    def get_cover_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.cover_image)

class ServiceDetailSerializer(serializers.ModelSerializer):
    benefits = ServiceBenefitSerializer(many=True, read_only=True)
    process_steps = ServiceProcessStepSerializer(many=True, read_only=True)
    faqs = ServiceFAQSerializer(many=True, read_only=True)
    cover_image_url = serializers.SerializerMethodField()

    class Meta:
        model = Service
        fields = [
            'id', 'title', 'slug', 'icon_name', 'description', 'long_description', 
            'cover_image_url', 'benefits', 'process_steps', 'faqs'
        ]

    def get_cover_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.cover_image)


# ==============================================================================
#  GENERAL CONTENT SERIALIZERS
# ==============================================================================

class EnquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = Enquiry
        fields = ['id', 'first_name', 'last_name', 'email', 'phone', 'project_type', 'budget', 'message']

class TeamMemberSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = TeamMember
        fields = ['id', 'name', 'role', 'image_url', 'description']

    def get_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.image)

class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = ['id', 'question', 'answer']

# --- NEW: Serializer for the main Gallery page ---
class GalleryItemSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = GalleryItem
        fields = ['id', 'title', 'category', 'image_url', 'description']
    
    def get_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.image)

# ==============================================================================
#  PAGE & SITE SETTINGS SERIALIZERS
# ==============================================================================

class GlobalSettingsSerializer(serializers.ModelSerializer):
    logo_url = serializers.SerializerMethodField()
    logo_light_url = serializers.SerializerMethodField()
    favicon_url = serializers.SerializerMethodField()
    
    class Meta:
        model = GlobalSettings
        # --- UPDATED: Added tiktok_url, removed linkedin_url ---
        fields = [
            'site_name', 'logo_url', 'logo_light_url', 'favicon_url', 'footer_address', 
            'footer_phone', 'footer_email', 'footer_copyright', 'facebook_url', 
            'instagram_url', 'tiktok_url', 'google_maps_embed_url'
        ]

    def get_logo_url(self, obj):
        return get_full_url(self.context.get('request'), obj.logo)

    def get_logo_light_url(self, obj):
        return get_full_url(self.context.get('request'), obj.logo_light)

    def get_favicon_url(self, obj):
        return get_full_url(self.context.get('request'), obj.favicon)

class AboutPageContentSerializer(serializers.ModelSerializer):
    hero_image_url = serializers.SerializerMethodField()
    team_members = TeamMemberSerializer(many=True, read_only=True)

    class Meta:
        model = AboutPageContent
        fields = [
            'hero_title', 'hero_description', 'hero_image_url', 'story_title', 
            'story_content', 'values_title', 'team_title', 'team_members'
        ]

    def get_hero_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.hero_image)

class HomePageTestimonialSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()
    class Meta:
        model = ProjectTestimonial
        fields = ['text', 'author', 'role', 'rating']

    def get_role(self, obj):
        if hasattr(obj, 'project') and obj.project:
            return f"{obj.project.category.name} Project, {obj.project.location}"
        return "Valued Client"

class HomePageContentSerializer(serializers.ModelSerializer):
    dwh_image_url = serializers.SerializerMethodField()
    trusted_image_1_url = serializers.SerializerMethodField()
    trusted_image_2_url = serializers.SerializerMethodField()
    trusted_image_3_url = serializers.SerializerMethodField()
    trusted_image_4_url = serializers.SerializerMethodField()

    featured_services = ServiceListSerializer(many=True, read_only=True)
    featured_projects = ProjectListSerializer(many=True, read_only=True)
    featured_testimonials = HomePageTestimonialSerializer(many=True, read_only=True)
    recent_blog_posts = BlogPostListSerializer(many=True, read_only=True)

    class Meta:
        model = HomePageContent
        fields = [
            'hero_main_heading', 'hero_subheading', 'hero_welcome_text', 'hero_specialization_text',
            'dwh_title', 'dwh_description', 'dwh_image_url', 'dwh_years_experience',
            'trusted_title', 'trusted_description', 'trusted_image_1_url', 'trusted_image_2_url',
            'trusted_image_3_url', 'trusted_image_4_url',
            'services_title', 'services_description', 'featured_services',
            'portfolio_title', 'portfolio_description', 'featured_projects',
            'process_title', 'process_description',
            'testimonial_title', 'testimonial_description', 'featured_testimonials',
            'blog_title', 'blog_description', 'recent_blog_posts',
            'cta_title', 'cta_description',
        ]
        
    def get_dwh_image_url(self, obj):
        return get_full_url(self.context.get('request'), obj.dwh_image)
    def get_trusted_image_1_url(self, obj):
        return get_full_url(self.context.get('request'), obj.trusted_image_1)
    def get_trusted_image_2_url(self, obj):
        return get_full_url(self.context.get('request'), obj.trusted_image_2)
    def get_trusted_image_3_url(self, obj):
        return get_full_url(self.context.get('request'), obj.trusted_image_3)
    def get_trusted_image_4_url(self, obj):
        return get_full_url(self.context.get('request'), obj.trusted_image_4)