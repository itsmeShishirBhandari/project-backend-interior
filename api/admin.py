from django.contrib import admin
from django.utils.html import format_html
from solo.admin import SingletonModelAdmin
from .models import *

# ==============================================================================
#  INLINE CLASSES
# ==============================================================================

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    fields = ('image', 'caption', 'image_preview')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="150" height="auto" />', obj.image.url)
        return "(No image)"
    image_preview.short_description = 'Image Preview'

class ProjectTestimonialInline(admin.StackedInline):
    model = ProjectTestimonial
    can_delete = False
    verbose_name_plural = 'Testimonial'

# --- NEW: Inline for multiple blog post images ---
class BlogPostImageInline(admin.TabularInline):
    model = BlogPostImage
    extra = 1
    fields = ('image', 'caption', 'image_preview')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="150" height="auto" />', obj.image.url)
        return "(No image)"
    image_preview.short_description = 'Image Preview'


class ServiceBenefitInline(admin.TabularInline):
    model = ServiceBenefit
    extra = 1

class ServiceProcessStepInline(admin.StackedInline):
    model = ServiceProcessStep
    extra = 1
    ordering = ('step_number',)

class ServiceFAQInline(admin.StackedInline):
    model = ServiceFAQ
    extra = 1

# ==============================================================================
#  MODEL ADMIN REGISTRATIONS
# ==============================================================================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'date', 'client')
    list_filter = ('category', 'date')
    search_fields = ('title', 'client', 'description')
    inlines = [ProjectImageInline, ProjectTestimonialInline]
    fieldsets = (
        (None, {'fields': ('title', 'category', 'date', 'location', 'client')}),
        ('Content for Listing Page', {'fields': ('cover_image', 'description')}),
        ('Detailed Content for Project Page', {
            'classes': ('collapse',),
            'fields': ('area', 'duration', 'budget', 'rating', 'challenge', 'solution', 'features')
        }),
    )

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'date')
    list_filter = ('category', 'author', 'date')
    search_fields = ('title', 'content', 'excerpt')
    prepopulated_fields = {'slug': ('title',)}
    # --- UPDATED: Added BlogPostImageInline ---
    inlines = [BlogPostImageInline]

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ServiceBenefitInline, ServiceProcessStepInline, ServiceFAQInline]
    
@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('email', 'first_name', 'last_name', 'project_type', 'submitted_at')
    list_filter = ('submitted_at', 'project_type')
    readonly_fields = [f.name for f in Enquiry._meta.fields]
    def has_add_permission(self, request): return False
    def has_change_permission(self, request, obj=None): return False

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'order')
    list_editable = ('order',)
    search_fields = ('name', 'role')

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('question', 'answer')
    list_filter = ('is_active',)

# --- NEW: Admin for the GalleryItem model ---
@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'image_preview', 'category', 'order')
    list_editable = ('order',)
    list_filter = ('category',)
    search_fields = ('title', 'description')

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="150" height="auto" />', obj.image.url)
        return "(No image)"
    image_preview.short_description = 'Image Preview'


# ==============================================================================
#  SINGLETON MODEL REGISTRATION
# ==============================================================================

@admin.register(GlobalSettings)
class GlobalSettingsAdmin(SingletonModelAdmin):
    fieldsets = (
        ('Brand Identity', {'fields': ('site_name', 'logo', 'logo_light', 'favicon')}),
        ('Footer Content', {'fields': ('footer_address', 'footer_phone', 'footer_email', 'footer_copyright')}),
        # --- UPDATED: Added tiktok_url and removed linkedin_url ---
        ('Social Media Links', {'fields': ('facebook_url', 'instagram_url', 'tiktok_url')}),
        ('Other Integrations', {'fields': ('google_maps_embed_url',)}),
    )

@admin.register(HomePageContent)
class HomePageContentAdmin(SingletonModelAdmin):
    fieldsets = (
        ('Hero Section', {'fields': ('hero_main_heading', 'hero_subheading', 'hero_welcome_text', 'hero_specialization_text')}),
        ('Designing with Heart Section', {'fields': ('dwh_title', 'dwh_description', 'dwh_image', 'dwh_years_experience')}),
        ('Trusted Partner Section', {'fields': ('trusted_title', 'trusted_description', 'trusted_image_1', 'trusted_image_2', 'trusted_image_3', 'trusted_image_4')}),
        ('Services Section', {'fields': ('services_title', 'services_description')}),
        ('Portfolio Section', {'fields': ('portfolio_title', 'portfolio_description')}),
        ('Process Section', {'fields': ('process_title', 'process_description')}),
        ('Testimonials Section', {'fields': ('testimonial_title', 'testimonial_description')}),
        ('Blog Section', {'fields': ('blog_title', 'blog_description')}),
        ('Final CTA Section', {'fields': ('cta_title', 'cta_description')}),
    )

@admin.register(AboutPageContent)
class AboutPageContentAdmin(SingletonModelAdmin):
    fieldsets = (
        ('Hero Section', {'fields': ('hero_title', 'hero_description', 'hero_image')}),
        ('Our Story Section', {'fields': ('story_title', 'story_content')}),
        ('Values & Team Section', {'fields': ('values_title', 'team_title')}),
    )