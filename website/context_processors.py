"""Verified site-wide brand, SEO, and contact context for Medowa Global."""

from django.conf import settings


def site_metadata(request):
    """Expose verified company metadata and asset flags to all templates."""
    base_dir = settings.BASE_DIR
    use_local_vendor = (base_dir / 'static' / 'vendor' / 'gsap' / 'gsap.min.js').is_file()
    use_local_fonts = (
        base_dir / 'static' / 'fonts' / 'dm-sans-latin-400-normal.woff2'
    ).is_file()

    canonical_url = f'{settings.SITE_URL}{request.path}'

    return {
        'SITE_URL': settings.SITE_URL,
        'CANONICAL_URL': canonical_url,
        'USE_LOCAL_VENDOR': use_local_vendor,
        'USE_LOCAL_FONTS': use_local_fonts,
        'BRAND': {
            'name': 'Medowa Global',
            'legal_name': 'Medowa Global Pvt Ltd',
            'tagline': 'Connecting Strategy with Results',
            'default_title': 'Digital Marketing Agency in India - Medowa Global',
            'default_description': (
                'Medowa Global helps businesses worldwide grow with customized digital '
                'marketing, SEO, paid advertising, social media, and web development solutions.'
            ),
            'phone_india': '+91 799 41 777 54',
            'phone_india_href': 'tel:+917994177754',
            'phone_oman': '+968 9668 3770',
            'phone_oman_href': 'tel:+96896683770',
            'socials': {
                'linkedin': 'https://in.linkedin.com/company/medowaofficial',
                'youtube': 'https://www.youtube.com/@medowaofficial',
                'instagram': 'https://www.instagram.com/medowaonline',
                'facebook': 'https://www.facebook.com/medowaonline',
                'x': 'https://x.com/medowaofficial',
            },
        },
        'NAV_SERVICE_GROUPS': [
            {
                'label': 'Engineering & Innovation',
                'items': [
                    {'title': 'Software Development', 'href': '/services/software-development/'},
                    {'title': 'Website Development', 'href': '/services/website-development/'},
                    {'title': 'Custom Web Applications', 'href': '/services/custom-web-applications/'},
                    {'title': 'Mobile App Development', 'href': '/services/mobile-app-development/'},
                ],
            },
            {
                'label': 'Digital Growth & Strategy',
                'items': [
                    {'title': 'GEO / AI Search Optimization', 'href': '/services/geo-ai-search-optimization/'},
                    {'title': 'SEO', 'href': '/services/seo/'},
                    {'title': 'AI Digital Marketing', 'href': '/services/ai-digital-marketing/'},
                    {'title': 'Digital Marketing Services', 'href': '/services/digital-marketing-services/'},
                    {'title': 'Content Marketing', 'href': '/services/content-marketing/'},
                ],
            },
            {
                'label': 'Intelligent Systems & Automation',
                'items': [
                    {'title': 'AI Automations', 'href': '/services/ai-automations/'},
                    {'title': 'Agentic AI', 'href': '/services/agentic-ai/'},
                    {'title': 'n8n Workflows', 'href': '/services/n8n-workflows/'},
                    {'title': 'WhatsApp Automation', 'href': '/services/whatsapp-automation/'},
                    {'title': 'AI Chatbots', 'href': '/services/ai-chatbots/'},
                ],
            },
            {
                'label': 'Digital Experience & Design',
                'items': [
                    {'title': 'UI/UX Design', 'href': '/services/ui-ux-design/'},
                    {'title': 'Branding', 'href': '/services/branding/'},
                    {'title': 'User Experience', 'href': '/services/user-experience/'},
                    {'title': 'Creative Design', 'href': '/services/creative-design/'},
                ],
            },
        ],
        'NAV_PORTFOLIO_ITEMS': [
            {
                'title': 'Our Products',
                'subtitle': 'Proprietary platforms & digital products',
                'href': '/products/',
            },
            {
                'title': 'Our Works',
                'subtitle': 'Websites, poster works & growth case studies',
                'href': '/our-works/',
            },
        ],
        'NAV_ABOUT_ITEMS': [
            {
                'title': 'About Us',
                'subtitle': 'Our story, vision & global offices',
                'href': '/about-us/',
            },
            {
                'title': 'Careers',
                'subtitle': 'Join our team in Kerala & Oman',
                'href': '/careers/',
            },
            {
                'title': 'Blogs',
                'subtitle': 'Insights on SEO, SaaS & digital growth',
                'href': '/blog/',
            },
        ],
    }
