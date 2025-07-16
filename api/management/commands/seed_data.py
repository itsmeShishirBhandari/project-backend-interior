# api/management/commands/seed_data.py

import random
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from faker import Faker
from api.models import (
    Category, Project, ProjectImage, ProjectTestimonial,
    BlogPost, Service, ServiceBenefit, ServiceProcessStep, ServiceFAQ,
    TeamMember, GlobalSettings, HomePageContent, AboutPageContent, FAQ
)

# Initialize Faker for generating random data
fake = Faker()

class Command(BaseCommand):
    help = 'Seeds the database with dummy data for the interior design website'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to seed the database...'))

        # 1. Clean up old data to prevent duplicates
        self.clean_data()

        # 2. Create foundational data
        self.create_categories()
        
        # 3. Create model instances
        self.create_services()
        self.create_projects()
        self.create_blog_posts()
        self.create_team_members()
        self.create_faqs()  # <-- ADDED
        self.create_singleton_pages()

        self.stdout.write(self.style.SUCCESS('Database has been successfully seeded!'))

    def clean_data(self):
        self.stdout.write('Cleaning up old data...')
        Project.objects.all().delete()
        BlogPost.objects.all().delete()
        Service.objects.all().delete()
        TeamMember.objects.all().delete()
        FAQ.objects.all().delete() # <-- ADDED
        Category.objects.all().delete() # Clean categories last
        
        # Singleton models can also be cleared if needed, but often you want to keep them.
        # If you want a full reset, uncomment the lines below.
        # GlobalSettings.objects.all().delete()
        # HomePageContent.objects.all().delete()
        # AboutPageContent.objects.all().delete()
        self.stdout.write(self.style.SUCCESS('Old data cleaned up.'))


    def create_categories(self):
        self.stdout.write('Creating categories...')
        categories = [
            "Residential", "Commercial", "Hospitality", "Healthcare", 
            "Design Tips", "Trends", "Renovation"
        ]
        for cat_name in categories:
            Category.objects.get_or_create(name=cat_name, defaults={'slug': slugify(cat_name)})
        self.stdout.write(self.style.SUCCESS(f'{len(categories)} categories created or verified.'))

    def create_services(self):
        self.stdout.write('Creating services...')
        services_data = [
            # ... (Your existing services_data is fine, keep it here) ...
             {
                "title": "Residential Interior Design",
                "icon_name": "Home",
                "description": "Transform your home into a beautiful, functional living space that reflects your personality and lifestyle.",
                "long_description": "<p>Our residential service covers everything from single room makeovers to complete home transformations. We focus on creating spaces that are not only aesthetically pleasing but also perfectly suited to your daily life.</p>",
                "benefits": ["Increased property value", "Personalized design solutions", "Improved functionality"],
                "process_steps": [
                    {"step_number": "01", "title": "Discovery Call", "description": "<p>We get to know you and your vision for the space.</p>"},
                    {"step_number": "02", "title": "Concept Design", "description": "<p>We present mood boards and initial 3D concepts.</p>"},
                ],
                "faqs": [
                    {"question": "How long does a room design take?", "answer": "<p>Typically 2-4 weeks from concept to completion.</p>"}
                ]
            },
            {
                "title": "Commercial Space Design",
                "icon_name": "Building",
                "description": "Create professional, productive work environments that enhance your business image.",
                "long_description": "<p>We design offices, retail spaces, and restaurants that are both beautiful and functional, ensuring a great experience for your customers and employees.</p>",
                "benefits": ["Enhanced brand image", "Improved employee productivity", "Better customer experience"],
                "process_steps": [
                    {"step_number": "01", "title": "Brand Analysis", "description": "<p>Understanding your brand and business goals.</p>"},
                    {"step_number": "02", "title": "Space Planning", "description": "<p>Optimizing layout for workflow and customer flow.</p>"},
                ],
                "faqs": [
                    {"question": "Do you handle construction?", "answer": "<p>We manage the entire project, including coordinating with contractors.</p>"}
                ]
            }
        ]
        
        for data in services_data:
            service, _ = Service.objects.get_or_create(title=data['title'], defaults={
                'slug': slugify(data['title']),
                'icon_name': data['icon_name'],
                'description': data['description'],
                'long_description': data['long_description']
            })
            for benefit in data['benefits']:
                ServiceBenefit.objects.get_or_create(service=service, benefit=benefit)
            for step in data['process_steps']:
                ServiceProcessStep.objects.get_or_create(service=service, step_number=step['step_number'], defaults=step)
            for faq in data['faqs']:
                ServiceFAQ.objects.get_or_create(service=service, question=faq['question'], defaults=faq)
        self.stdout.write(self.style.SUCCESS(f'{len(services_data)} services created.'))


    def create_projects(self):
        self.stdout.write('Creating projects...')
        categories = list(Category.objects.filter(name__in=["Residential", "Commercial", "Hospitality"]))
        if not categories:
            self.stdout.write(self.style.WARNING('No project categories found. Skipping project creation.'))
            return
            
        for i in range(10):
            project = Project.objects.create(
                title=f"Elegant {random.choice(categories).name} Project {i+1}",
                category=random.choice(categories),
                location=fake.city(),
                date=fake.date_between(start_date='-2y', end_date='today'),
                description=fake.paragraph(nb_sentences=3),
                client=f"{fake.company()} Inc.",
                area=f"{random.randint(1000, 5000)} sq ft",
                duration=f"{random.randint(2, 8)} months",
                budget=f"NPR {random.randint(5, 50)},00,000",
                rating=round(random.uniform(4.5, 5.0), 1),
                challenge="<p>The primary challenge was to maximize natural light while maintaining privacy in a dense urban setting.</p>",
                solution="<p>We introduced large, strategically placed windows and used a light color palette with reflective surfaces to amplify daylight.</p>",
                features="<ul><li>Open-plan living space</li><li>Custom, locally-sourced cabinetry</li><li>Smart home integration for lighting and climate</li></ul>"
            )
            if i % 2 == 0:
                ProjectTestimonial.objects.create(
                    project=project,
                    text=f"<p>{fake.paragraph(nb_sentences=2)}</p>",
                    author=fake.name(),
                    rating=5
                )
            # Note: Cannot seed ImageFields directly without files. Add them via admin.
        self.stdout.write(self.style.SUCCESS('10 projects created.'))


    def create_blog_posts(self):
        self.stdout.write('Creating blog posts...')
        categories = list(Category.objects.filter(name__in=["Design Tips", "Trends", "Renovation"]))
        if not categories:
            self.stdout.write(self.style.WARNING('No blog categories found. Skipping blog post creation.'))
            return

        for i in range(8):
            title = f"The Ultimate Guide to {random.choice(categories).name} in 2025 - Part {i+1}"
            BlogPost.objects.create(
                title=title,
                slug=slugify(title),
                category=random.choice(categories),
                excerpt=fake.paragraph(nb_sentences=2),
                author=fake.name(),
                date=fake.date_between(start_date='-1y', end_date='today'),
                content=f"<h2>Introduction</h2><p>{fake.paragraph(nb_sentences=5)}</p><h2>Main Points</h2><p>{fake.paragraph(nb_sentences=8)}</p>",
                tags="design, modern, nepal, interior"
            )
        self.stdout.write(self.style.SUCCESS('8 blog posts created.'))

    def create_team_members(self):
        self.stdout.write('Creating team members...')
        team_data = [
            {"name": "Rajesh Sharma", "role": "Founder & Lead Designer", "description": "<p>With over 10 years of experience, Rajesh leads our design vision with passion and expertise.</p>"},
            {"name": "Priya Thapa", "role": "Senior Interior Designer", "description": "<p>Priya specializes in residential design and has a keen eye for creating harmonious color palettes and textures.</p>"},
            {"name": "Amit Gurung", "role": "Project Manager", "description": "<p>Amit ensures that all our projects run smoothly, on time, and within budget, from conception to completion.</p>"}
        ]
        for i, member_data in enumerate(team_data):
            TeamMember.objects.get_or_create(name=member_data['name'], defaults={'order': i, **member_data})
        self.stdout.write(self.style.SUCCESS(f'{len(team_data)} team members created.'))

    # --- NEW METHOD ---
    def create_faqs(self):
        self.stdout.write('Creating FAQs...')
        faqs_data = [
            {"question": "How long does a typical project take?", "answer": "<p>Project timelines can vary greatly depending on the scope and complexity. A single room design might take 4-8 weeks, while a full home renovation could take several months. We provide a detailed project timeline after our initial consultation.</p>"},
            {"question": "Do you provide 3D visualizations of the design?", "answer": "<p>Absolutely! We provide detailed 3D visualizations and renderings as a key part of our design process. This helps you visualize the final design, make decisions confidently, and ensure the outcome meets your expectations before any construction begins.</p>"},
            {"question": "What is included in your initial consultation?", "answer": "<p>Our initial consultation includes a deep dive into your vision, needs, and lifestyle. We conduct a thorough space analysis, discuss your budget and timeline, and present preliminary design concepts and ideas to kickstart the creative process.</p>"},
            {"question": "Do you work on projects outside of Kathmandu?", "answer": "<p>Yes, we proudly serve clients throughout all of Nepal. For projects located outside the Kathmandu Valley, additional travel and lodging costs may apply, which will be discussed and agreed upon transparently upfront.</p>"},
        ]
        for i, faq_data in enumerate(faqs_data):
            FAQ.objects.get_or_create(question=faq_data['question'], defaults={'order': i, **faq_data})
        self.stdout.write(self.style.SUCCESS(f'{len(faqs_data)} FAQs created.'))

    def create_singleton_pages(self):
        self.stdout.write('Creating singleton page content...')
        # Use get_or_create for singletons to avoid errors on re-running the seed
        GlobalSettings.objects.get_or_create(pk=1, defaults={
            "site_name": "Interior Points PVT.LTD.",
            "footer_address": "Shankhamul, Kathmandu, Nepal",
            "footer_phone": "+977-9812345678",
            "footer_email": "info@interiorpoints.com.np",
            "facebook_url": "https://facebook.com",
            "instagram_url": "https://instagram.com",
            "tiktok_url": "https://tiktok.com", # <-- CORRECTED
            "google_maps_embed_url": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3532.791763132646!2d85.3315720745778!3d27.69280912628045!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x39eb199fac846351%3A0x6284a86f773b4041!2sInterior%20Points%20Pvt.%20Ltd.!5e0!3m2!1sen!2snp!4v1720542385311!5m2!1sen!2snp"
        })
        HomePageContent.objects.get_or_create(pk=1) # The defaults are in the model, this is enough
        AboutPageContent.objects.get_or_create(pk=1)
        self.stdout.write(self.style.SUCCESS('Singleton page content created or verified.'))