from django.views.generic import TemplateView


class HomeView(TemplateView):
    """Homepage view rendering all approved homepage sections."""

    template_name = 'website/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'Digital Marketing Agency in India - Medowa Global',
                'meta_description': (
                    'Medowa Global helps businesses worldwide grow with customized digital '
                    'marketing, SEO, paid advertising, social media, and web development solutions.'
                ),
            }
        )
        return context


class AboutView(TemplateView):
    """About Us page view (built section by section)."""

    template_name = 'website/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'About Medowa Global | Digital Marketing Agency in India',
                'meta_description': (
                    'From Techbound Innovations in Kerala to Medowa Global Pvt Ltd — 15+ years of '
                    'web engineering and digital marketing expertise across 6+ countries.'
                ),
            }
        )
        return context


class PortfolioDataMixin:
    """Shared verified portfolio & product data for Portfolio, Products, and Works views."""

    PRODUCT_ITEMS = [
        {
            'title': 'SmartB Digital Business Card Platform',
            'category': 'saas-platforms',
            'category_label': 'SaaS Platforms',
            'image': 'images/portfolio/smartb-platform.webp',
            'alt': 'SmartB Digital Business Card Platform built by Medowa Global',
            'summary': 'Full-stack SaaS product enabling instant digital business cards, analytics, and team networking.',
            'tags': ['SaaS Product', 'Full-Stack', 'Brand Identity'],
        },
        {
            'title': 'Codelayer ERP Platform',
            'category': 'enterprise-software',
            'category_label': 'Enterprise Software',
            'image': 'images/portfolio/codelayer-erp.webp',
            'alt': 'Codelayer ERP Platform showcase designed by Medowa Global',
            'summary': 'Specialized ERP & enterprise web platform built for operational scale and B2B conversion.',
            'tags': ['Enterprise ERP', 'Web Platform', 'UI/UX'],
        },
    ]

    WORK_ITEMS = [
        {
            'title': 'Codelayer Website',
            'category': 'websites',
            'category_label': 'Websites',
            'image': 'images/portfolio/codelayer-erp.webp',
            'alt': 'Codelayer Website designed by Medowa Global',
            'summary': 'Enterprise web platform and B2B conversion experience built for high-intent SaaS buyers.',
            'tags': ['Web Design', 'UI/UX', 'B2B Growth'],
        },
        {
            'title': 'RTS Website',
            'category': 'websites',
            'category_label': 'Websites',
            'image': 'images/portfolio/rts-website.webp',
            'alt': 'RTS Website digital experience designed by Medowa Global',
            'summary': 'Modern digital presence and lead-generation funnel for specialized training.',
            'tags': ['Website', 'SEO', 'Lead Generation'],
        },
        {
            'title': 'GreenNest Business Centre',
            'category': 'digital-growth',
            'category_label': 'Digital Growth & SEO',
            'image': 'images/portfolio/greennest-coworking.webp',
            'alt': 'GreenNest Business Centre coworking website and growth campaign by Medowa Global',
            'summary': 'Conversion-focused coworking website, local SEO engine, and paid acquisition in Kochi.',
            'tags': ['Local SEO', 'Paid Ads', 'Web Development'],
        },
        {
            'title': 'SmartB Launch & Creative Posters',
            'category': 'posters-creative',
            'category_label': 'Poster & Creative Works',
            'image': 'images/portfolio/smartb-platform.webp',
            'alt': 'SmartB brand creative and campaign poster showcase by Medowa Global',
            'summary': 'Brand identity, social campaign posters, and launch creatives crafted for high engagement.',
            'tags': ['Poster Design', 'Brand Identity', 'Social Creatives'],
        },
    ]

    @staticmethod
    def build_categories(items):
        counts = {}
        labels = {}
        for item in items:
            slug = item['category']
            counts[slug] = counts.get(slug, 0) + 1
            labels[slug] = item['category_label']
        return [
            {'slug': slug, 'label': labels[slug], 'count': count}
            for slug, count in counts.items()
        ]


class PortfolioView(PortfolioDataMixin, TemplateView):
    """Main Portfolio hub showcasing both Our Products and Our Works."""

    template_name = 'website/portfolio.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'Portfolio — Products & Works | Medowa Global',
                'meta_description': (
                    'Explore Medowa Global proprietary digital products alongside client websites, '
                    'poster campaigns, and full-funnel digital growth works.'
                ),
                'hero_id': 'portfolio-hero',
                'hero_kicker': 'Portfolio',
                'hero_title': 'Portfolio',
                'hero_count': len(self.PRODUCT_ITEMS) + len(self.WORK_ITEMS),
                'hero_lead': (
                    'Proprietary digital products and client works crafted across web engineering, '
                    'creative design, and measurable growth.'
                ),
                'product_items': self.PRODUCT_ITEMS,
                'work_items': self.WORK_ITEMS,
            }
        )
        return context


class ProductsView(PortfolioDataMixin, TemplateView):
    """Dedicated Our Products showcase page."""

    template_name = 'website/products.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        items = self.PRODUCT_ITEMS
        context.update(
            {
                'page_title': 'Our Products | Medowa Global',
                'meta_description': (
                    'Discover Medowa Global proprietary SaaS platforms and enterprise software '
                    'products built for modern businesses.'
                ),
                'hero_id': 'products-hero',
                'hero_kicker': 'Our Products',
                'hero_title': 'Our products',
                'hero_count': len(items),
                'hero_lead': (
                    'Proprietary SaaS platforms and software products engineered in-house '
                    'to solve real business workflows.'
                ),
                'archive_items': items,
                'archive_categories': self.build_categories(items),
                'archive_total': len(items),
            }
        )
        return context


class WorksView(PortfolioDataMixin, TemplateView):
    """Dedicated Our Works showcase page (websites, poster works, digital growth)."""

    template_name = 'website/works.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        items = self.WORK_ITEMS
        context.update(
            {
                'page_title': 'Our Works | Medowa Global',
                'meta_description': (
                    'Browse Medowa Global client websites, poster & creative design works, '
                    'and performance marketing campaigns.'
                ),
                'hero_id': 'portfolio-hero',
                'hero_kicker': 'Our Works',
                'hero_title': 'Our works',
                'hero_count': len(items),
                'hero_lead': (
                    'Client websites, brand posters, creative campaigns, and digital growth '
                    'systems built to win better clients.'
                ),
                'archive_items': items,
                'archive_categories': self.build_categories(items),
                'archive_total': len(items),
            }
        )
        return context
