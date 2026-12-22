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
                'label': 'Search & Paid',
                'items': [
                    {'title': 'Search Engine Optimization', 'href': '#services'},
                    {'title': 'Search Engine Marketing', 'href': '#services'},
                    {'title': 'Paid Advertising', 'href': '#services'},
                    {'title': 'Lead Generation', 'href': '#services'},
                ],
            },
            {
                'label': 'Social & Brand',
                'items': [
                    {'title': 'Social Media Management', 'href': '#services'},
                    {'title': 'Social Media Marketing', 'href': '#services'},
                    {'title': 'Influencer Marketing', 'href': '#services'},
                    {'title': 'Content Marketing', 'href': '#services'},
                ],
            },
            {
                'label': 'Web & Commerce',
                'items': [
                    {'title': 'Web Development', 'href': '#services'},
                    {'title': 'Ecommerce Development', 'href': '#services'},
                    {'title': 'User Experience', 'href': '#services'},
                    {'title': 'CRM', 'href': '#services'},
                ],
            },
            {
                'label': 'Strategy & AI',
                'items': [
                    {'title': 'Digital Strategy & Consulting', 'href': '#services'},
                    {'title': 'AI Digital Marketing', 'href': '#services'},
                    {'title': 'Analytics & Data', 'href': '#services'},
                    {'title': 'Online Reputation', 'href': '#services'},
                ],
            },
        ],
    }
