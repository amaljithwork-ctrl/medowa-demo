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

    AWARDS = [
        {
            'year': '2022',
            'title': 'Digital BIMA Awards',
            'category': 'Digital Media and Advertising',
            'image': 'images/awards/bima-awards-2022.webp',
            'alt': 'BIMA Awards Winner 2022 badge',
        },
        {
            'year': '2021',
            'title': 'RAR Digital Awards',
            'category': 'Digital Marketing Feedback',
            'image': 'images/awards/rar-digital-awards.webp',
            'alt': 'RAR Digital Awards recognition badge',
        },
        {
            'year': '2019',
            'title': 'UpCity Best of Marketing & Advertising',
            'category': 'Digital Media and Advertising',
            'image': 'images/awards/upcity-best-marketing.webp',
            'alt': 'UpCity Best of Marketing and Advertising Winner badge',
        },
        {
            'year': '2019',
            'title': 'Clutch Top Marketing Agency',
            'category': 'Digital Media and Advertising',
            'image': 'images/awards/clutch-top-agency.webp',
            'alt': 'Clutch Top Advertising and Marketing Agencies badge',
        },
        {
            'year': '2018',
            'title': 'UpCity Top Ad Agency',
            'category': 'Digital Media and Advertising',
            'image': 'images/awards/upcity-top-ad-agency.webp',
            'alt': 'UpCity Marketplace Top Ad Agency badge',
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'About Medowa Global | Digital Marketing Agency in India',
                'meta_description': (
                    'From Techbound Innovations in Kerala to Medowa Global Pvt Ltd — 15+ years of '
                    'web engineering and digital marketing expertise across 6+ countries.'
                ),
                'awards': self.AWARDS,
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


class ServicesView(TemplateView):
    """All Services overview page with sticky category directory."""

    template_name = 'website/services.html'

    SERVICE_GROUPS = [
        {
            'id': 'engineering',
            'number': '01',
            'label': 'Engineering & Innovation',
            'summary': 'Fast, scalable software, websites, and mobile apps engineered to convert and grow.',
            'items': [
                {
                    'code': '1.1',
                    'title': 'Software Development',
                    'url_name': 'website:service_software_development',
                    'description': 'Custom enterprise software, internal tools, and scalable backend systems tailored around your operations.',
                    'tags': ['Enterprise Software', 'APIs', 'Architecture'],
                },
                {
                    'code': '1.2',
                    'title': 'Website Development',
                    'url_name': 'website:service_website_development',
                    'description': 'High-converting websites, corporate portals, and ecommerce platforms built for speed, SEO, and trust.',
                    'tags': ['Corporate Sites', 'Ecommerce', 'Performance'],
                },
                {
                    'code': '1.3',
                    'title': 'Custom Web Applications',
                    'url_name': 'website:service_custom_web_applications',
                    'description': 'CRMs, client portals, SaaS dashboards, and bespoke web platforms built around how your team works.',
                    'tags': ['SaaS', 'Dashboards', 'Client Portals'],
                },
                {
                    'code': '1.4',
                    'title': 'Mobile App Development',
                    'url_name': 'website:service_mobile_app_development',
                    'description': 'iOS and Android mobile applications paired with secure cloud backends and intuitive admin panels.',
                    'tags': ['iOS & Android', 'Cross-Platform', 'Cloud Backend'],
                },
            ],
        },
        {
            'id': 'growth',
            'number': '02',
            'label': 'Digital Growth & Strategy',
            'summary': 'Search visibility, AI discovery, and performance campaigns built for measurable ROI.',
            'items': [
                {
                    'code': '2.1',
                    'title': 'GEO / AI Search Optimization',
                    'url_name': 'website:service_geo_ai_search',
                    'description': 'Position your brand to be cited and recommended across AI search engines, LLMs, and answer platforms.',
                    'tags': ['AI Search', 'Entity SEO', 'Citation Strategy'],
                },
                {
                    'code': '2.2',
                    'title': 'SEO',
                    'url_name': 'website:service_seo',
                    'description': 'Technical SEO, on-page architecture, and authority growth engineered to rank for high-intent keywords.',
                    'tags': ['Technical SEO', 'Local SEO', 'Organic Growth'],
                },
                {
                    'code': '2.3',
                    'title': 'AI Digital Marketing',
                    'url_name': 'website:service_ai_digital_marketing',
                    'description': 'AI-assisted audience targeting, creative testing, and predictive funnel optimization for lower acquisition costs.',
                    'tags': ['AI Targeting', 'Predictive Analytics', 'Conversion'],
                },
                {
                    'code': '2.4',
                    'title': 'Digital Marketing Services',
                    'url_name': 'website:service_digital_marketing_services',
                    'description': 'Full-funnel paid search, Meta ads, and lead generation campaigns managed for qualified pipeline.',
                    'tags': ['Paid Ads', 'Lead Generation', 'Performance'],
                },
                {
                    'code': '2.5',
                    'title': 'Content Marketing',
                    'url_name': 'website:service_content_marketing',
                    'description': 'Editorial strategy, landing page copy, and search-backed content that builds authority and drives demand.',
                    'tags': ['Content Strategy', 'Copywriting', 'Thought Leadership'],
                },
            ],
        },
        {
            'id': 'automation',
            'number': '03',
            'label': 'Intelligent Systems & Automation',
            'summary': 'AI agents, n8n pipelines, and conversational automation that eliminate manual bottlenecks.',
            'items': [
                {
                    'code': '3.1',
                    'title': 'AI Automations',
                    'url_name': 'website:service_ai_automations',
                    'description': 'End-to-end operational automation connecting your CRM, marketing tools, and internal reporting.',
                    'tags': ['Process Automation', 'CRM Sync', 'AI Pipelines'],
                },
                {
                    'code': '3.2',
                    'title': 'Agentic AI',
                    'url_name': 'website:service_agentic_ai',
                    'description': 'Autonomous multi-step AI agents built to research, qualify leads, and execute complex workflows.',
                    'tags': ['AI Agents', 'Tool Calling', 'Decision Systems'],
                },
                {
                    'code': '3.3',
                    'title': 'n8n Workflows',
                    'url_name': 'website:service_n8n_workflows',
                    'description': 'Reliable, self-hosted or cloud n8n integrations linking APIs, webhooks, and business notifications.',
                    'tags': ['n8n', 'Webhooks', 'API Integration'],
                },
                {
                    'code': '3.4',
                    'title': 'WhatsApp Automation',
                    'url_name': 'website:service_whatsapp_automation',
                    'description': 'Automated WhatsApp Business lead qualification, instant follow-ups, booking flows, and CRM updates.',
                    'tags': ['WhatsApp API', 'Lead Capture', 'Instant Reply'],
                },
                {
                    'code': '3.5',
                    'title': 'AI Chatbots',
                    'url_name': 'website:service_ai_chatbots',
                    'description': 'Custom-trained conversational assistants for 24/7 customer support, onboarding, and appointment booking.',
                    'tags': ['24/7 Support', 'RAG Knowledge', 'Lead Qualification'],
                },
            ],
        },
        {
            'id': 'design',
            'number': '04',
            'label': 'Digital Experience & Design',
            'summary': 'Interfaces and brand systems people trust in seconds and use effortlessly.',
            'items': [
                {
                    'code': '4.1',
                    'title': 'UI/UX Design',
                    'url_name': 'website:service_ui_ux_design',
                    'description': 'Conversion-focused web and product interfaces designed from research, wireframes, and scalable design systems.',
                    'tags': ['UI/UX', 'Design Systems', 'Prototypes'],
                },
                {
                    'code': '4.2',
                    'title': 'Branding',
                    'url_name': 'website:service_branding',
                    'description': 'Visual identity systems, logo architecture, and brand guidelines that distinguish you in competitive markets.',
                    'tags': ['Brand Identity', 'Guidelines', 'Visual Language'],
                },
                {
                    'code': '4.3',
                    'title': 'User Experience',
                    'url_name': 'website:service_user_experience',
                    'description': 'User journey mapping, information architecture, and usability optimization to maximize engagement.',
                    'tags': ['UX Research', 'User Flows', 'Conversion UX'],
                },
                {
                    'code': '4.4',
                    'title': 'Creative Design',
                    'url_name': 'website:service_creative_design',
                    'description': 'Campaign visuals, social media creatives, launch posters, and motion-ready assets built for brand recall.',
                    'tags': ['Campaign Creatives', 'Posters', 'Social Assets'],
                },
            ],
        },
    ]

    FAQ_ITEMS = [
        {
            'question': 'Can we hire Medowa Global for just one service?',
            'answer': (
                'Yes. Many clients start with a single engagement — such as SEO & GEO, '
                'a custom website, or an n8n/WhatsApp automation — and expand into other '
                'disciplines once they see measurable traction.'
            ),
        },
        {
            'question': 'How does pricing work across the four disciplines?',
            'answer': (
                'Engineering, AI automation, and branding projects are scoped with clear fixed '
                'milestones, while ongoing SEO, GEO, and performance marketing run on transparent '
                'monthly retainers tied to clear KPIs.'
            ),
        },
        {
            'question': 'Is there an advantage to bundling engineering and growth?',
            'answer': (
                'Yes. When the same senior team builds your website, tracks conversions, and runs '
                'your SEO and paid acquisition, you avoid agency handoff delays and get unified '
                'attribution from day one.'
            ),
        },
        {
            'question': 'Do you handle strategy as well as execution?',
            'answer': (
                'Every engagement begins with discovery, technical auditing, and a growth or '
                'architecture roadmap before our designers, developers, and marketers execute.'
            ),
        },
        {
            'question': 'Can we start small and scale up over time?',
            'answer': (
                'Absolutely. We design modular web architectures, CRM pipelines, and marketing '
                'funnels so you can launch quickly and layer on mobile apps, AI agents, or new '
                'markets without rebuilding from scratch.'
            ),
        },
        {
            'question': 'Who actually builds and manages our project?',
            'answer': (
                'Your work is handled directly by our in-house engineers, AI specialists, '
                'designers, and digital strategists across our Trivandrum, Kochi, and Muscat '
                'offices — never outsourced to disconnected freelancers.'
            ),
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'Services — Engineering, Growth, AI & Design | Medowa Global',
                'meta_description': (
                    'Software & web development, SEO & GEO, AI digital marketing, agentic AI '
                    'automations, and UI/UX design from one senior team at Medowa Global.'
                ),
                'service_groups': self.SERVICE_GROUPS,
                'faq_items': self.FAQ_ITEMS,
            }
        )
        return context


class WebsiteDevelopmentView(TemplateView):
    """Dedicated Website Development service page (Custom & WordPress)."""

    template_name = 'website/services/detail.html'

    HERO_STATS = [
        {'label': 'Lighthouse Score', 'value': '90', 'suffix': '+', 'note': 'Out of 100'},
        {'label': 'Tech Stack', 'value': 'Custom', 'note': 'Or WordPress CMS'},
        {'label': 'Load Time Target', 'prefix': '<', 'value': '2', 'suffix': 's', 'note': 'Optimized on every build'},
        {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
    ]

    SHOWCASE_ITEMS = [
        {
            'num': '01',
            'title': 'Presentation websites',
            'description': (
                'The site that presents your business and turns visitors into inquiries, '
                'built from scratch in custom code or WordPress: fast, secure, and easy to edit.'
            ),
            'image': 'images/portfolio/rts-website.webp',
            'alt': 'RTS corporate presentation website built by Medowa Global',
            'project_label': 'RTS Website',
            'project_cat': 'Corporate Web',
        },
        {
            'num': '02',
            'title': 'WordPress websites',
            'description': (
                'Custom-designed WordPress websites engineered without bloated page builders — '
                'clean blocks, Core Web Vitals speed, and effortless content management.'
            ),
            'image': 'images/portfolio/greennest-coworking.webp',
            'alt': 'GreenNest Business Centre WordPress website by Medowa Global',
            'project_label': 'GreenNest Business Centre',
            'project_cat': 'WordPress & SEO',
        },
        {
            'num': '03',
            'title': 'Online stores & ecommerce',
            'description': (
                'High-converting ecommerce storefronts built on WooCommerce or custom stacks '
                'with fast product filtering, mobile checkout, and SEO-ready catalog pages.'
            ),
            'image': 'images/portfolio/smartb-platform.webp',
            'alt': 'SmartB ecommerce and digital platform built by Medowa Global',
            'project_label': 'SmartB Platform',
            'project_cat': 'Digital Commerce',
        },
        {
            'num': '04',
            'title': 'Custom web platforms',
            'description': (
                'Bespoke web applications, booking systems, and B2B portals engineered around '
                'your exact workflows, integrations, and security standards.'
            ),
            'image': 'images/portfolio/codelayer-erp.webp',
            'alt': 'Codelayer enterprise web platform built by Medowa Global',
            'project_label': 'Codelayer ERP',
            'project_cat': 'Web Platform',
        },
        {
            'num': '05',
            'title': 'Multilingual websites',
            'description': (
                'Multi-language, multi-region websites tailored for brands scaling across '
                'India, Oman, the GCC, and international markets with clean hreflang SEO.'
            ),
            'image': 'images/portfolio/rts-website.webp',
            'alt': 'Multilingual global business website by Medowa Global',
            'project_label': 'Global Presence',
            'project_cat': 'India & Oman',
        },
        {
            'num': '06',
            'title': 'SaaS product websites',
            'description': (
                'Conversion-focused SaaS marketing websites with interactive product demos, '
                'clear positioning, and fast-loading landing pages built to drive signups.'
            ),
            'image': 'images/portfolio/smartb-platform.webp',
            'alt': 'SmartB SaaS product website built by Medowa Global',
            'project_label': 'SmartB SaaS',
            'project_cat': 'SaaS Product',
        },
    ]

    PROCESS_STEPS = [
        {
            'num': '01',
            'title': 'Kickoff',
            'description': (
                'We align on your business goals, gather content and brand assets, '
                'and confirm the technical scope and timeline in writing.'
            ),
        },
        {
            'num': '02',
            'title': 'Design',
            'description': (
                'The layout, visual system, and key conversion pages — approved by you '
                'before any production code or WordPress theme is built.'
            ),
        },
        {
            'num': '03',
            'title': 'Development',
            'description': (
                'The approved design becomes a fast, responsive custom or WordPress website, '
                'connected to your CMS, forms, analytics, and CRM.'
            ),
        },
        {
            'num': '04',
            'title': 'Testing and launch',
            'description': (
                'We test every page across desktop and mobile browsers, tune Core Web Vitals '
                'and SEO metadata, and launch with post-launch support.'
            ),
        },
    ]

    WEB_DEV_FAQ_ITEMS = [
        {
            'question': 'What types of website development projects do you take on?',
            'answer': (
                'We build corporate presentation websites, custom WordPress & WooCommerce '
                'sites, ecommerce stores, booking platforms, and custom web applications '
                'tailored to your business goals.'
            ),
        },
        {
            'question': 'How long does a typical website project take?',
            'answer': (
                'Most presentation and WordPress websites launch in 3 to 5 weeks, while '
                'larger ecommerce stores or custom web platforms typically take 6 to 10 weeks '
                'depending on scope and integrations.'
            ),
        },
        {
            'question': 'Should we choose custom code or WordPress?',
            'answer': (
                'WordPress is ideal when your team wants effortless content editing and rapid '
                'campaign publishing. Custom development is best for bespoke web apps, portals, '
                'or specialized performance requirements. We help you pick the right fit.'
            ),
        },
        {
            'question': 'Do you include SEO, mobile responsiveness, and speed optimization?',
            'answer': (
                'Yes. Every build is mobile-first, structured with semantic HTML5 and schema '
                'markup, and tuned for fast load times and high Lighthouse scores.'
            ),
        },
        {
            'question': 'Do you offer support and maintenance after launch?',
            'answer': (
                'Yes. We provide post-launch bug fixes, security updates, performance '
                'monitoring, and ongoing feature enhancements as your business grows.'
            ),
        },
        {
            'question': 'How do we get started?',
            'answer': (
                'Share your goals using the quote form below or call our Trivandrum or Muscat '
                'office. We will schedule a quick discovery call and send a clear proposal.'
            ),
        },
    ]

    INCLUDED_ITEMS = [
        {
            'title': 'Custom or WordPress build',
            'description': 'Developed around your business, responsive and tested across modern desktop and mobile browsers.',
        },
        {
            'title': "A CMS you'll actually use",
            'description': 'Your team updates pages, blogs, and media effortlessly without breaking layouts or calling a developer.',
        },
        {
            'title': 'SEO and speed foundation',
            'description': 'Schema markup, semantic HTML, XML sitemap, and a Core Web Vitals-optimized build from day one.',
        },
        {
            'title': 'Integrations and tracking',
            'description': 'Forms wired to your CRM or WhatsApp, plus GA4 and Tag Manager with clean conversion events.',
        },
        {
            'title': 'Hosting and launch',
            'description': 'Configured on reliable cloud or WordPress hosting with CDN, SSL certificates, caching, and backups.',
        },
        {
            'title': 'Full ownership & 30-day support',
            'description': 'Complete codebase or WordPress admin handoff, documentation, and 30 days of post-launch support.',
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'Custom & WordPress Website Development | Medowa Global',
                'meta_description': (
                    'Custom-coded and WordPress website development by Medowa Global — '
                    'fast, SEO-ready, conversion-focused websites built for ambitious businesses.'
                ),
                'hero_kicker': 'Custom & WordPress Web Development',
                'hero_title_lines': ['Custom web development'],
                'hero_lead': (
                    'Websites, online stores, and web platforms built in custom code or WordPress: '
                    'quick to load, ready for SEO, and easy to edit. Built around your brand and conversion goals.'
                ),
                'hero_stats': self.HERO_STATS,
                'showcase_title_lines': ['Custom & WordPress', 'web development services'],
                'showcase_items': self.SHOWCASE_ITEMS,
                'process_title_lines': ['How we build your', 'website, step by step'],
                'process_cta_label': 'Get a web development quote',
                'process_steps': self.PROCESS_STEPS,
                'faq_title_lines': ['Web', 'development', 'FAQs'],
                'service_faq_items': self.WEB_DEV_FAQ_ITEMS,
                'included_lead': (
                    'Everything below is part of every web development project, at a clear scope agreed before we start.'
                ),
                'included_items': self.INCLUDED_ITEMS,
            }
        )
        return context


class SoftwareDevelopmentView(TemplateView):
    """Dedicated Custom Software Development service page."""

    template_name = 'website/services/detail.html'

    HERO_STATS = [
        {'label': 'Workflow Fit', 'value': '100', 'suffix': '%', 'note': 'Built around your operations'},
        {'label': 'Architecture', 'value': 'Unified', 'note': 'Web, API & admin on one stack'},
        {'label': 'Post-Launch Support', 'value': '30', 'note': 'Days included after go-live'},
        {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
    ]

    SHOWCASE_ITEMS = [
        {
            'num': '01',
            'title': 'Custom CRM & ERP',
            'description': (
                'Tailored CRM, ERP, and lead-management systems built around your sales stages, '
                'permissions, and reporting — replacing scattered spreadsheets.'
            ),
            'image': 'images/portfolio/codelayer-erp.webp',
            'alt': 'Codelayer custom ERP software built by Medowa Global',
            'project_label': 'Codelayer ERP',
            'project_cat': 'Enterprise Software',
        },
        {
            'num': '02',
            'title': 'Process automation',
            'description': (
                'Repetitive manual work handled by the system: automated approvals, invoices, '
                'notifications, and data sync across your business tools.'
            ),
            'image': 'images/portfolio/smartb-platform.webp',
            'alt': 'Business process automation platform built by Medowa Global',
            'project_label': 'SmartB Platform',
            'project_cat': 'Automation & SaaS',
        },
        {
            'num': '03',
            'title': 'Dashboards and reports',
            'description': (
                'Real-time executive and operations dashboards turning live database metrics '
                'into clear KPIs, exports, and actionable insights.'
            ),
            'image': 'images/portfolio/codelayer-erp.webp',
            'alt': 'Real-time analytics dashboard designed by Medowa Global',
            'project_label': 'Analytics Suite',
            'project_cat': 'Operations BI',
        },
        {
            'num': '04',
            'title': 'Client & vendor portals',
            'description': (
                'Secure self-service portals where customers or partners track orders, '
                'documents, tickets, and payments in one branded workspace.'
            ),
            'image': 'images/portfolio/rts-website.webp',
            'alt': 'Client portal web software built by Medowa Global',
            'project_label': 'Client Portal',
            'project_cat': 'B2B Portal',
        },
        {
            'num': '05',
            'title': 'Internal team applications',
            'description': (
                'Role-based internal tools for scheduling, inventory, HR, or field operations '
                'accessible from desktop and mobile browsers anywhere.'
            ),
            'image': 'images/portfolio/greennest-coworking.webp',
            'alt': 'Internal operations web app built by Medowa Global',
            'project_label': 'Workspace Ops',
            'project_cat': 'Internal Tools',
        },
    ]

    PROCESS_STEPS = [
        {
            'num': '01',
            'title': 'Discovery & spec',
            'description': (
                'We map your existing workflows, user roles, and integrations, then lock in '
                'a clear technical architecture and delivery roadmap.'
            ),
        },
        {
            'num': '02',
            'title': 'UI/UX & data model',
            'description': (
                'Database schema, API contracts, and interactive screen prototypes approved '
                'by your stakeholders before sprint development begins.'
            ),
        },
        {
            'num': '03',
            'title': 'Engineering & APIs',
            'description': (
                'Clean, modular backend and frontend development with third-party CRM, '
                'payment, ERP, and WhatsApp integrations built in.'
            ),
        },
        {
            'num': '04',
            'title': 'QA, security & launch',
            'description': (
                'End-to-end testing, role-permission audits, cloud deployment, team training, '
                'and 30 days of post-launch support.'
            ),
        },
    ]

    FAQ_ITEMS = [
        {
            'question': 'What kind of custom software do you build?',
            'answer': (
                'We build custom CRMs, ERP modules, SaaS products, client and vendor portals, '
                'operations dashboards, and internal workflow tools tailored to your business.'
            ),
        },
        {
            'question': 'How long does custom software development take?',
            'answer': (
                'Focused MVP tools and portals typically launch in 4 to 8 weeks, while larger '
                'multi-role platforms are delivered in structured milestone sprints.'
            ),
        },
        {
            'question': 'Can you integrate with our existing tools and databases?',
            'answer': (
                'Yes. We build REST and webhook integrations for CRMs, payment gateways, '
                'accounting software, WhatsApp Business APIs, and n8n automation pipelines.'
            ),
        },
        {
            'question': 'Do we own the source code and data?',
            'answer': (
                'Yes. Upon project completion you receive full repository ownership, '
                'deployment documentation, and complete control over your cloud infrastructure.'
            ),
        },
        {
            'question': 'How do you handle security and user permissions?',
            'answer': (
                'Every system is built with role-based access control, encrypted transport, '
                'secure authentication, input validation, and automated database backups.'
            ),
        },
        {
            'question': 'How do we get started?',
            'answer': (
                'Send us your workflow requirements below or call our Trivandrum or Muscat '
                'team. We will schedule a technical discovery session and prepare a clear scope.'
            ),
        },
    ]

    INCLUDED_ITEMS = [
        {
            'title': 'Tailored architecture',
            'description': 'Clean, maintainable codebase designed around your exact workflows, roles, and scale.',
        },
        {
            'title': 'Role-based access & security',
            'description': 'Granular user permissions, audit-ready data handling, and secure authentication built in.',
        },
        {
            'title': 'API & tool integrations',
            'description': 'Connected to your CRM, payment gateway, email/WhatsApp notifications, and reporting.',
        },
        {
            'title': 'Testing & QA',
            'description': 'Thorough functional, responsive, and edge-case testing before anything goes live.',
        },
        {
            'title': 'Cloud deployment & backups',
            'description': 'Production deployment with SSL, monitoring, automated backups, and environment setup.',
        },
        {
            'title': 'Full source & 30-day support',
            'description': 'Complete repository handoff, documentation, team onboarding, and 30 days of support.',
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'Custom Software Development | Medowa Global',
                'meta_description': (
                    'Custom CRMs, ERPs, dashboards, client portals, and workflow software '
                    'engineered by Medowa Global for businesses across India, Oman, and worldwide.'
                ),
                'hero_kicker': 'Custom Software for Businesses',
                'hero_title_lines': ['Custom software', 'development'],
                'hero_lead': (
                    'CRMs, dashboards, client portals, and the automations that link them — built around '
                    'how your team really works. One unified system instead of scattered spreadsheets.'
                ),
                'hero_stats': self.HERO_STATS,
                'showcase_title_lines': ['Custom software', 'development services'],
                'showcase_items': self.SHOWCASE_ITEMS,
                'process_title_lines': ['How we build your', 'software, step by step'],
                'process_cta_label': 'Get a software development quote',
                'process_steps': self.PROCESS_STEPS,
                'faq_title_lines': ['Software', 'development', 'FAQs'],
                'service_faq_items': self.FAQ_ITEMS,
                'included_lead': (
                    'Everything below is part of every custom software project, at a clear scope agreed before we start.'
                ),
                'included_items': self.INCLUDED_ITEMS,
            }
        )
        return context


class CustomWebApplicationsView(TemplateView):
    """Dedicated Custom Web Applications service page."""

    template_name = 'website/services/detail.html'

    HERO_STATS = [
        {'label': 'Uptime Architecture', 'value': '99.9', 'suffix': '%', 'note': 'Cloud-ready scalability'},
        {'label': 'Code Ownership', 'value': '100', 'suffix': '%', 'note': 'Clean, documented repository'},
        {'label': 'Post-Launch Support', 'value': '30', 'note': 'Days included after go-live'},
        {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
    ]

    SHOWCASE_ITEMS = [
        {
            'num': '01',
            'title': 'SaaS web applications',
            'description': (
                'Multi-tenant SaaS platforms with subscription billing, role-based workspaces, '
                'and fast, intuitive interfaces built for recurring growth.'
            ),
            'image': 'images/portfolio/smartb-platform.webp',
            'alt': 'SmartB SaaS web application built by Medowa Global',
            'project_label': 'SmartB SaaS',
            'project_cat': 'SaaS Platform',
        },
        {
            'num': '02',
            'title': 'Booking & scheduling apps',
            'description': (
                'Real-time reservation engines, calendar sync, automated reminders, and '
                'online payment flows tailored for service and hospitality businesses.'
            ),
            'image': 'images/portfolio/greennest-coworking.webp',
            'alt': 'Booking and workspace web application built by Medowa Global',
            'project_label': 'GreenNest Portal',
            'project_cat': 'Booking System',
        },
        {
            'num': '03',
            'title': 'B2B customer & partner portals',
            'description': (
                'Secure self-service web portals where clients manage orders, invoices, '
                'documents, and support requests in real time.'
            ),
            'image': 'images/portfolio/codelayer-erp.webp',
            'alt': 'B2B customer portal web application built by Medowa Global',
            'project_label': 'Codelayer Portal',
            'project_cat': 'B2B Web App',
        },
        {
            'num': '04',
            'title': 'Interactive data dashboards',
            'description': (
                'Live analytics, reporting, and operational control panels connecting multiple '
                'APIs and databases into one responsive web interface.'
            ),
            'image': 'images/portfolio/codelayer-erp.webp',
            'alt': 'Interactive web dashboard built by Medowa Global',
            'project_label': 'Operations Hub',
            'project_cat': 'Analytics UI',
        },
        {
            'num': '05',
            'title': 'Marketplace & directory apps',
            'description': (
                'Searchable multi-vendor marketplaces, listing platforms, and custom directory '
                'web apps engineered for speed, filtering, and SEO.'
            ),
            'image': 'images/portfolio/rts-website.webp',
            'alt': 'Custom directory and listing web application by Medowa Global',
            'project_label': 'Platform Build',
            'project_cat': 'Web Application',
        },
    ]

    PROCESS_STEPS = [
        {
            'num': '01',
            'title': 'Product scoping',
            'description': (
                'We define core user journeys, permissions, third-party APIs, and a clear '
                'milestone roadmap before writing code.'
            ),
        },
        {
            'num': '02',
            'title': 'UX & system design',
            'description': (
                'Interactive wireframes, database schema, and component architecture reviewed '
                'and approved with your team.'
            ),
        },
        {
            'num': '03',
            'title': 'Full-stack build',
            'description': (
                'Scalable backend APIs, clean frontend engineering, authentication, payments, '
                'and automated notifications built in.'
            ),
        },
        {
            'num': '04',
            'title': 'Testing & deployment',
            'description': (
                'Cross-browser QA, performance tuning, cloud deployment with SSL/backups, '
                'and 30 days of post-launch support.'
            ),
        },
    ]

    FAQ_ITEMS = [
        {
            'question': 'What is the difference between a website and a custom web application?',
            'answer': (
                'A website primarily presents information and captures leads, while a custom '
                'web application handles interactive workflows — user accounts, dashboards, '
                'bookings, SaaS billing, and real-time data processing.'
            ),
        },
        {
            'question': 'Which technologies do you use for web applications?',
            'answer': (
                'We select the best fit for your product — including Python/Django, modern '
                'JavaScript, REST APIs, PostgreSQL, and cloud hosting with CDN and caching.'
            ),
        },
        {
            'question': 'Can our web application integrate with mobile apps and CRMs?',
            'answer': (
                'Yes. We design API-first architectures so your web app shares one backend '
                'with iOS/Android apps, CRMs, payment gateways, and n8n/WhatsApp automations.'
            ),
        },
        {
            'question': 'How long does it take to launch a custom web application?',
            'answer': (
                'Focused MVP web apps typically launch in 5 to 8 weeks, while multi-module '
                'SaaS or enterprise applications are delivered in structured milestone releases.'
            ),
        },
        {
            'question': 'Can we scale and add features after launch?',
            'answer': (
                'Yes. We write modular, well-documented code with clean database migrations '
                'so new features, roles, and integrations can be added smoothly.'
            ),
        },
        {
            'question': 'How do we get started?',
            'answer': (
                'Share your product idea or workflow requirements in the form below and our '
                'engineering team will schedule a discovery call.'
            ),
        },
    ]

    INCLUDED_ITEMS = [
        {
            'title': 'API-first architecture',
            'description': 'Clean, modular backend and frontend built for speed, reliability, and future mobile apps.',
        },
        {
            'title': 'Auth & role permissions',
            'description': 'Secure login, role-based access control, and protected user/admin workspaces.',
        },
        {
            'title': 'Payments & integrations',
            'description': 'Integrated with payment gateways, CRMs, email/WhatsApp alerts, and analytics.',
        },
        {
            'title': 'Responsive UX across devices',
            'description': 'Tested across desktop, tablet, and mobile browsers for friction-free daily use.',
        },
        {
            'title': 'Cloud deployment & SSL',
            'description': 'Configured on scalable cloud infrastructure with automated backups and monitoring.',
        },
        {
            'title': 'Full repository & 30-day support',
            'description': '100% source code ownership, documentation, and 30 days of post-launch support.',
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'Custom Web Applications | Medowa Global',
                'meta_description': (
                    'Scalable SaaS platforms, booking engines, client portals, and custom web '
                    'applications engineered by Medowa Global.'
                ),
                'hero_kicker': 'Web Applications & SaaS Engineering',
                'hero_title_lines': ['Custom web', 'applications'],
                'hero_lead': (
                    'Scalable SaaS products, booking engines, interactive dashboards, and client portals '
                    'engineered for speed, security, and seamless daily operations.'
                ),
                'hero_stats': self.HERO_STATS,
                'showcase_title_lines': ['Custom web', 'application services'],
                'showcase_items': self.SHOWCASE_ITEMS,
                'process_title_lines': ['How we build your', 'web app, step by step'],
                'process_cta_label': 'Get a web app quote',
                'process_steps': self.PROCESS_STEPS,
                'faq_title_lines': ['Web application', 'FAQs'],
                'service_faq_items': self.FAQ_ITEMS,
                'included_lead': (
                    'Everything below is part of every custom web application project, at a clear scope agreed before we start.'
                ),
                'included_items': self.INCLUDED_ITEMS,
            }
        )
        return context


class MobileAppDevelopmentView(TemplateView):
    """Dedicated Mobile App Development service page (iOS & Android)."""

    template_name = 'website/services/detail.html'

    HERO_STATS = [
        {'label': 'Platforms', 'value': 'iOS &', 'suffix': 'Android', 'note': 'One unified codebase'},
        {'label': 'Code Ownership', 'value': '100', 'suffix': '%', 'note': 'Full app & backend repo'},
        {'label': 'Post-Launch Support', 'value': '30', 'note': 'Days included after store launch'},
        {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
    ]

    SHOWCASE_ITEMS = [
        {
            'num': '01',
            'title': 'Cross-platform iOS & Android apps',
            'description': (
                'Smooth, native-feel mobile apps built from a single codebase for both App Store '
                'and Google Play — reducing build time and maintenance cost.'
            ),
            'image': 'images/portfolio/smartb-platform.webp',
            'alt': 'Cross-platform iOS and Android mobile app built by Medowa Global',
            'project_label': 'SmartB Mobile',
            'project_cat': 'iOS & Android',
        },
        {
            'num': '02',
            'title': 'Ecommerce & on-demand apps',
            'description': (
                'Customer shopping, booking, and delivery apps with push notifications, '
                'in-app payments, live order tracking, and loyalty features.'
            ),
            'image': 'images/portfolio/greennest-coworking.webp',
            'alt': 'On-demand booking and commerce mobile app built by Medowa Global',
            'project_label': 'Booking & Commerce',
            'project_cat': 'Mobile App',
        },
        {
            'num': '03',
            'title': 'Enterprise & field-team apps',
            'description': (
                'Internal mobile apps for sales, field service, attendance, and approvals '
                'synced directly with your ERP, CRM, and admin dashboard.'
            ),
            'image': 'images/portfolio/codelayer-erp.webp',
            'alt': 'Enterprise field-team mobile application built by Medowa Global',
            'project_label': 'Codelayer Field App',
            'project_cat': 'Enterprise Mobile',
        },
        {
            'num': '04',
            'title': 'Customer companion & SaaS apps',
            'description': (
                'Branded companion apps that extend your web platform with instant alerts, '
                'biometric login, offline access, and fast mobile workflows.'
            ),
            'image': 'images/portfolio/rts-website.webp',
            'alt': 'Customer companion mobile app built by Medowa Global',
            'project_label': 'Companion App',
            'project_cat': 'SaaS Mobile',
        },
    ]

    PROCESS_STEPS = [
        {
            'num': '01',
            'title': 'Product & flow mapping',
            'description': (
                'We map every screen, user role, offline need, and API endpoint before '
                'design or mobile engineering starts.'
            ),
        },
        {
            'num': '02',
            'title': 'Mobile UI/UX prototype',
            'description': (
                'Interactive iOS & Android prototypes designed for thumb-friendly navigation '
                'and approved by your team.'
            ),
        },
        {
            'num': '03',
            'title': 'App & backend build',
            'description': (
                'Mobile app engineering paired with secure cloud APIs, push notifications, '
                'payments, and an admin web panel.'
            ),
        },
        {
            'num': '04',
            'title': 'Testing & store launch',
            'description': (
                'Real-device QA, App Store & Google Play submission, analytics setup, '
                'and 30 days of post-launch support.'
            ),
        },
    ]

    FAQ_ITEMS = [
        {
            'question': 'Do you build for both iOS and Android?',
            'answer': (
                'Yes. We build cross-platform mobile apps for iOS and Android from one clean '
                'codebase, giving you native performance without paying twice for two separate builds.'
            ),
        },
        {
            'question': 'Do you also build the backend and admin dashboard?',
            'answer': (
                'Yes. Every mobile app can be paired with a custom backend API and web admin '
                'dashboard so your team can manage users, orders, and content in real time.'
            ),
        },
        {
            'question': 'Will you handle App Store and Google Play submission?',
            'answer': (
                'Yes. We prepare store assets, builds, and compliance checks and guide your '
                'app through Apple App Store and Google Play review until it is live.'
            ),
        },
        {
            'question': 'How long does mobile app development take?',
            'answer': (
                'Focused MVP mobile apps typically launch in 6 to 10 weeks, while full-featured '
                'multi-role platforms are delivered in structured milestone releases.'
            ),
        },
        {
            'question': 'Can the app integrate with our existing website, CRM, or WhatsApp?',
            'answer': (
                'Yes. We connect your mobile app to existing databases, CRMs, payment gateways, '
                'and automated WhatsApp or email notifications.'
            ),
        },
        {
            'question': 'How do we get started?',
            'answer': (
                'Share your app idea and target users in the form below and we will schedule '
                'a discovery call to outline scope, timeline, and investment.'
            ),
        },
    ]

    INCLUDED_ITEMS = [
        {
            'title': 'iOS & Android builds',
            'description': 'Production-ready mobile builds tested across real iOS and Android screen sizes.',
        },
        {
            'title': 'Backend API & admin panel',
            'description': 'Secure cloud APIs and a web dashboard to manage users, content, and analytics.',
        },
        {
            'title': 'Push notifications & auth',
            'description': 'Targeted push alerts, OTP/social login, and role-based user sessions built in.',
        },
        {
            'title': 'Payments & CRM sync',
            'description': 'Integrated with payment gateways, analytics events, and your CRM workflows.',
        },
        {
            'title': 'App Store & Play Store launch',
            'description': 'Store listing setup, compliance checks, and full submission support.',
        },
        {
            'title': 'Source ownership & 30-day support',
            'description': 'Full repository handoff, documentation, and 30 days of post-launch support.',
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'Mobile App Development (iOS & Android) | Medowa Global',
                'meta_description': (
                    'iOS and Android mobile app development with custom cloud backends and admin '
                    'dashboards engineered by Medowa Global.'
                ),
                'hero_kicker': 'iOS & Android App Engineering',
                'hero_title_lines': ['Mobile app', 'development'],
                'hero_lead': (
                    'Fast, intuitive iOS and Android mobile applications paired with secure cloud '
                    'backends and admin dashboards — built from one senior engineering team.'
                ),
                'hero_stats': self.HERO_STATS,
                'showcase_title_lines': ['Mobile app', 'development services'],
                'showcase_items': self.SHOWCASE_ITEMS,
                'process_title_lines': ['How we build your', 'mobile app, step by step'],
                'process_cta_label': 'Get a mobile app quote',
                'process_steps': self.PROCESS_STEPS,
                'faq_title_lines': ['Mobile app', 'development', 'FAQs'],
                'service_faq_items': self.FAQ_ITEMS,
                'included_lead': (
                    'Everything below is part of every mobile app project, at a clear scope agreed before we start.'
                ),
                'included_items': self.INCLUDED_ITEMS,
            }
        )
        return context


class GeoAiSearchView(TemplateView):
    """Dedicated GEO / AI Search Optimization service page (Growth layout)."""

    template_name = 'website/services/growth_detail.html'

    HERO_STATS = [
        {'label': 'AI Answer Engines', 'value': '5', 'suffix': '+', 'note': 'ChatGPT, Perplexity, Gemini & more'},
        {'label': 'Entity & Schema', 'value': '100', 'suffix': '%', 'note': 'Structured data & llms.txt ready'},
        {'label': 'Leads Generated', 'value': '600K', 'suffix': '+', 'note': 'Across organic & paid funnels'},
        {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
    ]

    PROBLEM_ITEMS = [
        {
            'tag': 'Gap 01',
            'title': 'Invisible inside AI answers',
            'description': (
                'Buyers ask ChatGPT, Perplexity, and Gemini who to hire before ever clicking a link. '
                'Without clear entity signals, AI models skip your brand and cite competitors.'
            ),
        },
        {
            'tag': 'Gap 02',
            'title': 'Missing schema & llms.txt context',
            'description': (
                'Most websites lack structured JSON-LD for services, pricing context, and FAQs, '
                'leaving crawlers and LLMs guessing what your company actually delivers.'
            ),
        },
        {
            'tag': 'Gap 03',
            'title': 'Generic pages that fail to convert',
            'description': (
                'Even when AI engines send high-intent traffic, slow or vague landing pages '
                'waste the visit instead of turning research into qualified leads.'
            ),
        },
        {
            'tag': 'Gap 04',
            'title': 'No AI citation tracking',
            'description': (
                'Traditional rank trackers ignore LLM share-of-voice, so teams keep publishing '
                'content without knowing which prompts actually drive recommendations.'
            ),
        },
    ]

    PLATFORM_ITEMS = [
        {
            'num': '01',
            'title': 'ChatGPT & OpenAI Search',
            'subtitle': 'Conversational discovery & recommendations',
            'description': (
                'Structure your brand entity, product capabilities, and third-party authority '
                'so OpenAI search cites your business in commercial recommendations.'
            ),
            'best_for': 'B2B services, SaaS products, and high-ticket agencies.',
            'tags': ['Entity Authority', 'Brand Mentions', 'Prompt Visibility', 'Citations'],
        },
        {
            'num': '02',
            'title': 'Google AI Overviews',
            'subtitle': 'Top-of-SERP summaries & organic SEO',
            'description': (
                'Combine technical SEO, schema markup, and concise answer blocks to earn '
                'featured placement inside Google AI Overviews and organic results.'
            ),
            'best_for': 'High-intent commercial searches and local/regional leaders.',
            'tags': ['AI Overviews', 'JSON-LD Schema', 'Technical SEO', 'Core Web Vitals'],
        },
        {
            'num': '03',
            'title': 'Perplexity AI',
            'subtitle': 'Research-driven citation engine',
            'description': (
                'Win source citations on research queries with structured comparison guides, '
                'verified case studies, and clean machine-readable pages.'
            ),
            'best_for': 'Decision-makers comparing vendors, software, and agencies.',
            'tags': ['Source Citations', 'Comparisons', 'Case Studies', 'llms.txt'],
        },
        {
            'num': '04',
            'title': 'Gemini & Claude',
            'subtitle': 'Enterprise & multimodal assistants',
            'description': (
                'Align Google Business Profile, structured schema, and authoritative web '
                'references so assistant ecosystems recommend you accurately.'
            ),
            'best_for': 'Multi-market brands across India, Oman, GCC, and global regions.',
            'tags': ['Knowledge Graph', 'Local Entities', 'Structured FAQs', 'Trust Signals'],
        },
    ]

    MONTHLY_ITEMS = [
        {
            'num': '01',
            'title': 'AI prompt auditing',
            'description': 'Regular testing of buyer prompts across ChatGPT, Perplexity, and Gemini.',
        },
        {
            'num': '02',
            'title': 'Schema & llms.txt updates',
            'description': 'Maintaining clean structured data as new services and case studies launch.',
        },
        {
            'num': '03',
            'title': 'Answer-ready content',
            'description': 'Publishing comparison pages, FAQs, and authoritative guides built for citations.',
        },
        {
            'num': '04',
            'title': 'Authority & entity signals',
            'description': 'Strengthening trusted mentions across industry directories and digital PR.',
        },
        {
            'num': '05',
            'title': 'Monthly visibility report',
            'description': 'Clear summary of AI citations, organic rankings, referral traffic, and leads.',
        },
        {
            'num': '06',
            'title': 'Monthly strategy call',
            'description': 'Reviewing wins, shifting prompt priorities, and next-month growth actions.',
        },
    ]

    PRICING_CARDS = [
        {
            'num': '01',
            'title': 'AI Visibility Audit',
            'description': (
                'A complete baseline across major AI engines, competitor citation gaps, '
                'technical schema health, and priority commercial prompts.'
            ),
        },
        {
            'num': '02',
            'title': 'Technical & Schema Setup',
            'description': (
                'One-time implementation of JSON-LD schema, llms.txt, semantic fixes, and '
                'GA4 AI-referral tracking on your website.'
            ),
        },
        {
            'num': '03',
            'title': 'Monthly GEO Retainer',
            'description': (
                'Fixed monthly scope for answer-ready content, citation building, prompt '
                'monitoring, and continuous conversion optimization.'
            ),
        },
    ]

    PRICING_CHECKS = [
        'Your domain, schema & llms.txt remain 100% yours',
        'Every content asset & landing page is yours to keep',
        'Transparent AI citation & GA4 conversion reporting',
        'Direct collaboration with our engineers & strategists',
    ]

    PROCESS_STEPS = [
        {
            'num': '01',
            'title': 'AI visibility audit',
            'description': (
                'We benchmark how ChatGPT, Perplexity, Gemini, and Google AI Overviews currently '
                'describe your brand versus your top competitors.'
            ),
        },
        {
            'num': '02',
            'title': 'Entity & schema setup',
            'description': (
                'We implement JSON-LD organization/service/FAQ schema, llms.txt, and clean '
                'semantic structure so AI engines parse your site effortlessly.'
            ),
        },
        {
            'num': '03',
            'title': 'Citation & content build',
            'description': (
                'We publish structured answer hubs, service comparisons, and authoritative '
                'mentions across trusted industry sources.'
            ),
        },
        {
            'num': '04',
            'title': 'Tracking & iteration',
            'description': (
                'Monthly monitoring of AI share-of-voice, referral traffic, and qualified leads '
                'with continuous optimization.'
            ),
        },
    ]

    FAQ_ITEMS = [
        {
            'question': 'What is GEO (Generative Engine Optimization) and how does it differ from SEO?',
            'answer': (
                'Traditional SEO focuses on ranking links in search results, while GEO optimizes '
                'your brand, structured data, and authoritative content so AI engines like '
                'ChatGPT, Perplexity, and Google AI Overviews directly cite and recommend you.'
            ),
        },
        {
            'question': 'Does GEO help our traditional Google SEO rankings too?',
            'answer': (
                'Yes. Clean semantic HTML, schema markup, fast Core Web Vitals, and deep '
                'authoritative content strengthen both Google organic rankings and AI citations.'
            ),
        },
        {
            'question': 'How long does it take to see results from GEO?',
            'answer': (
                'Technical schema and llms.txt updates take effect within weeks as crawlers '
                're-index your site, while broader AI share-of-voice and citation growth build '
                'steadily over 60 to 120 days.'
            ),
        },
        {
            'question': 'How do you measure AI search performance?',
            'answer': (
                'We track prompt-level brand mentions across major AI engines, referral '
                'sessions from AI platforms in GA4, organic impressions, and conversion leads.'
            ),
        },
        {
            'question': 'Can you optimize an existing website or WordPress site for GEO?',
            'answer': (
                'Yes. We can layer schema, llms.txt, technical fixes, and answer-ready content '
                'onto your existing custom or WordPress website without a full rebuild.'
            ),
        },
        {
            'question': 'How do we get started?',
            'answer': (
                'Request an AI visibility audit using the form below and our growth team will '
                'show you how your brand currently appears across AI search.'
            ),
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'GEO / AI Search Optimization | Medowa Global',
                'meta_description': (
                    'Generative Engine Optimization (GEO) and AI Search Optimization by Medowa Global — '
                    'get cited and recommended across ChatGPT, Perplexity, Gemini, and Google AI Overviews.'
                ),
                'hero_kicker': 'Generative Engine & AI Search Optimization',
                'hero_title_lines': ['GEO & AI search', 'optimization'],
                'hero_lead': (
                    'Get your brand cited, trusted, and recommended inside ChatGPT, Perplexity, '
                    'Gemini, and Google AI Overviews — built on structured data, entity authority, and clear content.'
                ),
                'hero_stats': self.HERO_STATS,
                'problem_title_lines': ['Most brands are invisible', 'inside AI search'],
                'problem_lead': (
                    'When buyers ask AI assistants for recommendations, traditional SEO alone no longer '
                    'decides who gets cited. Visibility breaks in four places.'
                ),
                'problem_items': self.PROBLEM_ITEMS,
                'problem_answer': (
                    'We combine web engineering, structured schema, entity authority, and conversion '
                    'content under one team — so AI engines cite you and buyers convert.'
                ),
                'platforms_title_lines': ['The right AI engines', 'for your buyer'],
                'platforms_lead': (
                    'We optimize where your buyers already ask questions, prove citation lift, then expand.'
                ),
                'platform_items': self.PLATFORM_ITEMS,
                'monthly_items': self.MONTHLY_ITEMS,
                'pricing_title_lines': ['Clear scope, all', 'agreed upfront'],
                'pricing_lead': (
                    'You get a transparent roadmap and fixed monthly scope before anything starts. '
                    'No percentage games, no surprise invoices.'
                ),
                'pricing_cards': self.PRICING_CARDS,
                'pricing_checks': self.PRICING_CHECKS,
                'pricing_cta_label': 'Get your GEO plan',
                'process_title_lines': ['How we win AI', 'search visibility, step by step'],
                'process_cta_label': 'Get an AI search audit',
                'process_steps': self.PROCESS_STEPS,
                'faq_title_lines': ['GEO & AI search', 'FAQs'],
                'service_faq_items': self.FAQ_ITEMS,
            }
        )
        return context


class SeoServiceView(TemplateView):
    """Dedicated SEO service page (Growth layout)."""

    template_name = 'website/services/growth_detail.html'

    HERO_STATS = [
        {'label': 'Experience', 'value': '15', 'suffix': '+', 'note': 'Years in organic search'},
        {'label': 'Leads Generated', 'value': '600K', 'suffix': '+', 'note': 'Across organic & paid funnels'},
        {'label': 'Countries Served', 'value': '6', 'suffix': '+', 'note': 'India, Oman, GCC & global'},
        {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Long-term growth partners'},
    ]

    PROBLEM_ITEMS = [
        {
            'tag': 'Gap 01',
            'title': 'Pages that never rank for buyer intent',
            'description': (
                'Targeting broad vanity keywords brings empty traffic while high-intent commercial '
                'searches go straight to better-structured competitors.'
            ),
        },
        {
            'tag': 'Gap 02',
            'title': 'Technical debt slowing down crawlers',
            'description': (
                'Slow Core Web Vitals, broken canonicals, duplicate URLs, and missing schema '
                'hold back even great content from reaching page one.'
            ),
        },
        {
            'tag': 'Gap 03',
            'title': 'Traffic without conversion paths',
            'description': (
                'Getting clicks is only half the job. Without clear landing page UX, proof, and '
                'CTAs, organic visitors leave without booking a call or submitting a lead.'
            ),
        },
        {
            'tag': 'Gap 04',
            'title': 'Reports full of impressions, not revenue',
            'description': (
                'Most agencies celebrate keyword movements while ignoring qualified inquiries, '
                'phone calls, and actual pipeline generated from organic search.'
            ),
        },
    ]

    PLATFORM_ITEMS = [
        {
            'num': '01',
            'title': 'Technical & Core Web Vitals SEO',
            'subtitle': 'Speed, crawlability & site architecture',
            'description': (
                'Clean URL hierarchy, XML sitemaps, canonical tags, mobile-first performance, '
                'and structured schema that Google rewards.'
            ),
            'best_for': 'Custom websites, WordPress builds, and large ecommerce catalogs.',
            'tags': ['Core Web Vitals', 'Schema Markup', 'Crawl Budget', 'Site Speed'],
        },
        {
            'num': '02',
            'title': 'On-Page & Commercial Content SEO',
            'subtitle': 'High-intent service & landing pages',
            'description': (
                'Keyword-mapped service pages, topic clusters, and internal linking built around '
                'what your buyers actually search when ready to hire.'
            ),
            'best_for': 'B2B companies, SaaS platforms, healthcare, and service brands.',
            'tags': ['Keyword Strategy', 'Service Pages', 'Topic Clusters', 'Internal Linking'],
        },
        {
            'num': '03',
            'title': 'Local & Multi-Location SEO',
            'subtitle': 'Google Business Profile & Maps ranking',
            'description': (
                'Dominate local pack rankings across Trivandrum, Kochi, Muscat, and target '
                'cities with verified citations, location pages, and review velocity.'
            ),
            'best_for': 'Clinics, coworking spaces, hospitality, and regional offices.',
            'tags': ['Google Maps', 'Local Citations', 'City Pages', 'Review Signals'],
        },
        {
            'num': '04',
            'title': 'Authority & Digital PR',
            'subtitle': 'Trusted backlinks & brand signals',
            'description': (
                'Ethical, editorial link acquisition and brand mentions that build domain '
                'authority without risky spam tactics.'
            ),
            'best_for': 'Competitive industries needing stronger domain trust.',
            'tags': ['Editorial Links', 'Digital PR', 'Competitor Gap', 'Brand Trust'],
        },
    ]

    MONTHLY_ITEMS = [
        {
            'num': '01',
            'title': 'Technical health monitoring',
            'description': 'Ongoing Search Console audits fixing crawl errors, redirects, and Core Web Vitals.',
        },
        {
            'num': '02',
            'title': 'On-page & metadata tuning',
            'description': 'Refining titles, headings, internal links, and schema across priority pages.',
        },
        {
            'num': '03',
            'title': 'SEO content production',
            'description': 'Publishing search-backed blogs, guides, and commercial landing pages every month.',
        },
        {
            'num': '04',
            'title': 'Authority link building',
            'description': 'Acquiring clean, relevant backlinks and local/industry citations.',
        },
        {
            'num': '05',
            'title': 'Conversion & lead tracking',
            'description': 'Measuring organic form submissions, calls, and qualified pipeline in GA4.',
        },
        {
            'num': '06',
            'title': 'Monthly strategy review',
            'description': 'Clear reporting on rankings, organic traffic, leads, and next month priorities.',
        },
    ]

    PRICING_CARDS = [
        {
            'num': '01',
            'title': 'Technical & Keyword Audit',
            'description': (
                'Full crawl audit, Core Web Vitals review, competitor keyword gap analysis, '
                'and a prioritized 90-day roadmap.'
            ),
        },
        {
            'num': '02',
            'title': 'On-Site Foundation Fixes',
            'description': (
                'Implementing technical fixes, schema markup, internal linking, and GA4 '
                'conversion tracking across your site.'
            ),
        },
        {
            'num': '03',
            'title': 'Monthly SEO Retainer',
            'description': (
                'Fixed monthly scope covering content, authority building, local/organic '
                'optimization, and transparent lead reporting.'
            ),
        },
    ]

    PRICING_CHECKS = [
        '100% white-hat, Google-compliant SEO practices',
        'Full access to Search Console, GA4 & ranking data',
        'Every page & content asset stays on your domain',
        'Direct collaboration with our SEO & web team',
    ]

    PROCESS_STEPS = [
        {
            'num': '01',
            'title': 'Technical & market audit',
            'description': (
                'We audit your site speed, indexing, backlink profile, and competitor rankings '
                'to find the fastest path to qualified traffic.'
            ),
        },
        {
            'num': '02',
            'title': 'Architecture & fixes',
            'description': (
                'We resolve technical bottlenecks, map commercial keywords to pages, and deploy '
                'clean JSON-LD schema.'
            ),
        },
        {
            'num': '03',
            'title': 'Content & authority',
            'description': (
                'We ship high-converting service pages, educational clusters, and clean editorial '
                'links month over month.'
            ),
        },
        {
            'num': '04',
            'title': 'Measure & scale',
            'description': (
                'We track rankings, organic leads, and conversion rates — doubling down on '
                'keywords that drive real revenue.'
            ),
        },
    ]

    FAQ_ITEMS = [
        {
            'question': 'How long does SEO take to show measurable results?',
            'answer': (
                'Technical fixes and on-page improvements often lift impressions within 4 to 6 weeks, '
                'while competitive rankings and compounding organic lead growth build over 3 to 6 months.'
            ),
        },
        {
            'question': 'Do you work on WordPress, Shopify, and custom-coded websites?',
            'answer': (
                'Yes. Because our SEO strategists work alongside our web developers, we implement '
                'technical fixes directly on WordPress, custom Django/React sites, and ecommerce stores.'
            ),
        },
        {
            'question': 'What is included in your monthly SEO retainer?',
            'answer': (
                'Technical monitoring, keyword-mapped content creation, on-page optimization, '
                'authority link building, local SEO (where relevant), and monthly conversion reporting.'
            ),
        },
        {
            'question': 'Do you also optimize for AI search (GEO) alongside Google SEO?',
            'answer': (
                'Yes. Every modern SEO engagement includes clean semantic structure and schema '
                'markup that supports both Google rankings and AI answer engines.'
            ),
        },
        {
            'question': 'Can you help with multi-city or international SEO?',
            'answer': (
                'Yes. We manage regional and international SEO campaigns across India, Oman, '
                'the GCC, and global markets.'
            ),
        },
        {
            'question': 'How do we get started?',
            'answer': (
                'Request a free SEO audit using the form below and we will share your top '
                'technical opportunities and ranking gaps.'
            ),
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'SEO Services — Technical, Local & Organic Growth | Medowa Global',
                'meta_description': (
                    'Result-driven SEO services by Medowa Global — technical SEO, commercial content, '
                    'local Maps ranking, and authority building for measurable lead growth.'
                ),
                'hero_kicker': 'Search Engine Optimization',
                'hero_title_lines': ['SEO built for', 'qualified leads'],
                'hero_lead': (
                    'Technical SEO, commercial landing pages, local Maps visibility, and clean authority '
                    'building — engineered to turn organic search into predictable revenue.'
                ),
                'hero_stats': self.HERO_STATS,
                'problem_title_lines': ['Why most SEO', 'fails to convert'],
                'problem_lead': (
                    'Ranking for the wrong keywords or sending traffic to slow pages wastes months. '
                    'Organic growth breaks in four places.'
                ),
                'problem_items': self.PROBLEM_ITEMS,
                'problem_answer': (
                    'Our web engineers, SEO strategists, and content writers work as one team — '
                    'fixing technical speed, ranking buyer-intent pages, and converting every click.'
                ),
                'platforms_title_lines': ['Four pillars of', 'compounding SEO'],
                'platforms_lead': (
                    'We fix your technical foundation first, then scale content, local presence, and authority.'
                ),
                'platform_items': self.PLATFORM_ITEMS,
                'monthly_items': self.MONTHLY_ITEMS,
                'pricing_title_lines': ['Clear scope, all', 'agreed upfront'],
                'pricing_lead': (
                    'A transparent 90-day roadmap and fixed monthly retainer before we start. '
                    'No vanity metrics, no long-term lock-ins.'
                ),
                'pricing_cards': self.PRICING_CARDS,
                'pricing_checks': self.PRICING_CHECKS,
                'pricing_cta_label': 'Get your SEO plan',
                'process_title_lines': ['How we grow your', 'organic traffic, step by step'],
                'process_cta_label': 'Get a free SEO audit',
                'process_steps': self.PROCESS_STEPS,
                'faq_title_lines': ['SEO', 'services', 'FAQs'],
                'service_faq_items': self.FAQ_ITEMS,
            }
        )
        return context


class AiDigitalMarketingView(TemplateView):
    """Dedicated AI Digital Marketing service page (Growth layout)."""

    template_name = 'website/services/growth_detail.html'

    HERO_STATS = [
        {'label': 'Leads Generated', 'value': '600K', 'suffix': '+', 'note': 'Across paid & organic funnels'},
        {'label': 'Experience', 'value': '15', 'suffix': '+', 'note': 'Years in digital growth'},
        {'label': 'Countries Served', 'value': '6', 'suffix': '+', 'note': 'India, Oman, GCC & global'},
        {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Performance-driven partnerships'},
    ]

    PROBLEM_ITEMS = [
        {
            'tag': 'Gap 01',
            'title': 'Ad spend wasted on guesswork targeting',
            'description': (
                'Static audience lists and slow manual bid tweaks burn budget on low-intent '
                'clicks before campaigns ever find your highest-value buyers.'
            ),
        },
        {
            'tag': 'Gap 02',
            'title': 'Broken conversion & server-side tracking',
            'description': (
                'Without clean server-side events and CRM feedback loops, ad platforms optimize '
                'for cheap clicks instead of qualified leads and closed revenue.'
            ),
        },
        {
            'tag': 'Gap 03',
            'title': 'Creative fatigue with no testing system',
            'description': (
                'Running three static ads until performance collapses kills ROAS. Winning campaigns '
                'need rapid creative variation, hook testing, and AI-assisted insights.'
            ),
        },
        {
            'tag': 'Gap 04',
            'title': 'Slow lead follow-up after the click',
            'description': (
                'Paying for leads only to reply hours later loses deals. AI-assisted qualification '
                'and instant WhatsApp/CRM routing capture buyers at peak intent.'
            ),
        },
    ]

    PLATFORM_ITEMS = [
        {
            'num': '01',
            'title': 'Google Ads & Performance Max',
            'subtitle': 'AI-assisted search & demand capture',
            'description': (
                'High-intent Search, YouTube, and Performance Max campaigns fed with clean '
                'offline conversion signals so bidding targets real buyers.'
            ),
            'best_for': 'High-intent B2B services, clinics, real estate, and ecommerce.',
            'tags': ['Search Ads', 'Performance Max', 'Conversion Signals', 'Remarketing'],
        },
        {
            'num': '02',
            'title': 'Meta Ads (Instagram & Facebook)',
            'subtitle': 'Creative-led acquisition & retargeting',
            'description': (
                'Rapid creative testing, Reels & carousel funnels, and server-side Conversions API '
                'tracking built to lower cost per qualified lead.'
            ),
            'best_for': 'D2C brands, healthcare, education, hospitality, and local services.',
            'tags': ['Reels & Video', 'Conversions API', 'Lead Funnels', 'Retargeting'],
        },
        {
            'num': '03',
            'title': 'LinkedIn & B2B Demand',
            'subtitle': 'Precision account & role targeting',
            'description': (
                'Targeted decision-maker campaigns paired with lead-gen forms and tailored landing '
                'pages for high-ticket B2B and SaaS pipelines.'
            ),
            'best_for': 'SaaS platforms, enterprise software, and B2B consulting.',
            'tags': ['Decision Makers', 'Lead Gen Forms', 'Account Targeting', 'Retargeting'],
        },
        {
            'num': '04',
            'title': 'AI Attribution & Lead Routing',
            'subtitle': 'Tracking, scoring & instant follow-up',
            'description': (
                'Connect GA4, Tag Manager, CRM stages, and WhatsApp automation so every campaign '
                'optimizes for qualified pipeline — not vanity clicks.'
            ),
            'best_for': 'Teams wanting full visibility from ad spend to closed deal.',
            'tags': ['GA4 & GTM', 'CRM Sync', 'WhatsApp Routing', 'ROAS Tracking'],
        },
    ]

    MONTHLY_ITEMS = [
        {
            'num': '01',
            'title': 'Campaign & bid optimization',
            'description': 'Continuous monitoring of budgets, search terms, audiences, and ROAS targets.',
        },
        {
            'num': '02',
            'title': 'Weekly creative & copy testing',
            'description': 'Fresh ad hooks, visuals, and AI-informed copy variations to beat fatigue.',
        },
        {
            'num': '03',
            'title': 'Landing page conversion tuning',
            'description': 'Refining headlines, offers, and forms so paid clicks convert at higher rates.',
        },
        {
            'num': '04',
            'title': 'Tracking & pixel health checks',
            'description': 'Ensuring GA4, Meta CAPI, and Google Ads conversion events stay accurate.',
        },
        {
            'num': '05',
            'title': 'Transparent performance report',
            'description': 'Clear breakdown of spend, cost per lead, qualified pipeline, and next steps.',
        },
        {
            'num': '06',
            'title': 'Monthly growth strategy call',
            'description': 'Aligning campaign priorities directly with the team executing your growth.',
        },
    ]

    PRICING_CARDS = [
        {
            'num': '01',
            'title': 'Direct Ad Spend',
            'description': (
                'Paid directly by you to Google, Meta, or LinkedIn. You control the budget, '
                'own the ad accounts, and see every rupee or dollar spent.'
            ),
        },
        {
            'num': '02',
            'title': 'Audit, Tracking & Setup',
            'description': (
                'One-time setup covering ad account audit, server-side tracking, CRM/WhatsApp '
                'wiring, and initial creative & campaign launch.'
            ),
        },
        {
            'num': '03',
            'title': 'Monthly Growth Retainer',
            'description': (
                'Fixed monthly fee for active campaign management, creative testing, landing page '
                'optimization, and transparent reporting.'
            ),
        },
    ]

    PRICING_CHECKS = [
        'Ad accounts, pixels & audience data stay 100% yours',
        'Ad spend goes directly to platforms, never marked up',
        'Every creative & landing page asset is yours to keep',
        'Live conversion tracking & transparent monthly reporting',
    ]

    PROCESS_STEPS = [
        {
            'num': '01',
            'title': 'Audit & tracking setup',
            'description': (
                'We audit past ad performance, fix GA4/pixel/CAPI tracking, and align on target '
                'cost per lead and ROAS.'
            ),
        },
        {
            'num': '02',
            'title': 'Creative & funnel build',
            'description': (
                'We craft high-converting ad creatives, landing pages, and instant CRM/WhatsApp '
                'lead capture flows.'
            ),
        },
        {
            'num': '03',
            'title': 'Launch & AI optimization',
            'description': (
                'We launch structured campaigns across your buyer channels and feed real conversion '
                'signals back to the ad algorithms.'
            ),
        },
        {
            'num': '04',
            'title': 'Scale winning angles',
            'description': (
                'We cut wasted spend, double down on winning creatives and keywords, and expand '
                'into new high-ROI audiences.'
            ),
        },
    ]

    FAQ_ITEMS = [
        {
            'question': 'How is AI Digital Marketing different from traditional ad management?',
            'answer': (
                'We pair human creative strategy with AI-assisted audience signals, server-side '
                'conversion feedback, rapid creative testing, and automated WhatsApp/CRM lead routing.'
            ),
        },
        {
            'question': 'Which ad platforms do you manage?',
            'answer': (
                'We manage Google Ads (Search, Performance Max, YouTube), Meta Ads (Instagram & '
                'Facebook), LinkedIn Ads, and remarketing funnels tailored to your audience.'
            ),
        },
        {
            'question': 'Do we pay ad spend directly to the platforms?',
            'answer': (
                'Yes. Your ad budget goes straight to Google, Meta, or LinkedIn using your own '
                'ad accounts, so you retain full ownership and billing transparency.'
            ),
        },
        {
            'question': 'Can you also build the landing pages and CRM integrations?',
            'answer': (
                'Yes. Because our web developers and performance marketers work under one roof, '
                'we build fast landing pages and wire forms directly into your CRM or WhatsApp.'
            ),
        },
        {
            'question': 'How soon can campaigns go live?',
            'answer': (
                'Tracking setup, creative production, and initial campaign launch typically take '
                '7 to 14 days from kickoff.'
            ),
        },
        {
            'question': 'How do we get started?',
            'answer': (
                'Share your target market and monthly growth goals in the form below and our '
                'performance team will prepare a tailored channel plan.'
            ),
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'AI Digital Marketing & Performance Growth | Medowa Global',
                'meta_description': (
                    'AI-powered digital marketing, Google & Meta Ads, conversion tracking, and '
                    'automated lead funnels built by Medowa Global.'
                ),
                'hero_kicker': 'AI-Powered Performance Marketing',
                'hero_title_lines': ['AI digital', 'marketing'],
                'hero_lead': (
                    'Data-backed Google, Meta, and LinkedIn campaigns paired with clean conversion '
                    'tracking, high-converting landing pages, and automated lead capture.'
                ),
                'hero_stats': self.HERO_STATS,
                'problem_title_lines': ['Most ad budgets leak', 'before anyone buys'],
                'problem_lead': (
                    'When ads underperform, the platform is rarely the problem. Budgets leak in four '
                    'places — and most agencies only look at one.'
                ),
                'problem_items': self.PROBLEM_ITEMS,
                'problem_answer': (
                    'Our engineers, designers, and performance marketers sit on one team — aligning '
                    'creatives, tracking, landing pages, and rapid testing.'
                ),
                'platforms_title_lines': ['The right platform', 'for your buyer'],
                'platforms_lead': (
                    'We start where your buyers already spend time, prove positive ROI, then scale.'
                ),
                'platform_items': self.PLATFORM_ITEMS,
                'monthly_items': self.MONTHLY_ITEMS,
                'pricing_title_lines': ['Three costs, all', 'agreed upfront'],
                'pricing_lead': (
                    'A clear growth plan and fixed monthly management fee before anything starts. '
                    'No percentage games, no surprise markups.'
                ),
                'pricing_cards': self.PRICING_CARDS,
                'pricing_checks': self.PRICING_CHECKS,
                'pricing_cta_label': 'Get your ads plan',
                'process_title_lines': ['How we scale your', 'campaigns, step by step'],
                'process_cta_label': 'Get a marketing proposal',
                'process_steps': self.PROCESS_STEPS,
                'faq_title_lines': ['AI digital', 'marketing', 'FAQs'],
                'service_faq_items': self.FAQ_ITEMS,
            }
        )
        return context


class DigitalMarketingServicesView(TemplateView):
    """Dedicated Digital Marketing Services page (Growth layout)."""

    template_name = 'website/services/growth_detail.html'

    HERO_STATS = [
        {'label': 'Experience', 'value': '15', 'suffix': '+', 'note': 'Years driving online growth'},
        {'label': 'Leads Generated', 'value': '600K', 'suffix': '+', 'note': 'Across search, social & paid'},
        {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across B2B, D2C & services'},
        {'label': 'Countries Served', 'value': '6', 'suffix': '+', 'note': 'India, Oman, GCC & global'},
    ]

    PROBLEM_ITEMS = [
        {
            'tag': 'Gap 01',
            'title': 'Disconnected channels & vendors',
            'description': (
                'When one team handles social posts, another runs ads, and a third manages your '
                'website, messaging fragments and leads fall through the cracks.'
            ),
        },
        {
            'tag': 'Gap 02',
            'title': 'Vanity likes instead of qualified leads',
            'description': (
                'Impressions and follower spikes look good in decks, but without conversion '
                'funnels and intent targeting they do not grow revenue.'
            ),
        },
        {
            'tag': 'Gap 03',
            'title': 'Landing pages that waste ad clicks',
            'description': (
                'Sending paid traffic to slow, generic homepages kills conversion rates. Every '
                'campaign needs fast, focused pages built around the offer.'
            ),
        },
        {
            'tag': 'Gap 04',
            'title': 'Zero visibility on true ROI',
            'description': (
                'Without GA4 conversion events, call/WhatsApp tracking, and CRM attribution, '
                'you never know which channel actually pays back.'
            ),
        },
    ]

    PLATFORM_ITEMS = [
        {
            'num': '01',
            'title': 'Search Engine Marketing (Google Ads)',
            'subtitle': 'High-intent Search, Shopping & YouTube',
            'description': (
                'Capture buyers actively searching for your products and services with tightly '
                'structured keyword groups, negative lists, and conversion tracking.'
            ),
            'best_for': 'Capturing existing demand with measurable cost per lead.',
            'tags': ['Google Search', 'Shopping Ads', 'YouTube', 'Remarketing'],
        },
        {
            'num': '02',
            'title': 'Social Media Marketing & Meta Ads',
            'subtitle': 'Instagram, Facebook & LinkedIn growth',
            'description': (
                'Scroll-stopping creatives, Reels, brand storytelling, and paid acquisition '
                'campaigns engineered to build trust and generate inquiries.'
            ),
            'best_for': 'Brand awareness, D2C sales, clinics, hospitality, and B2B.',
            'tags': ['Meta Ads', 'Social Content', 'Reels & Video', 'LinkedIn B2B'],
        },
        {
            'num': '03',
            'title': 'Search & Local Visibility (SEO)',
            'subtitle': 'Compounding organic traffic & Maps',
            'description': (
                'Technical SEO, commercial landing pages, and Google Business Profile optimization '
                'that reduce long-term reliance on paid ads.'
            ),
            'best_for': 'Sustainable inbound pipeline and regional dominance.',
            'tags': ['Technical SEO', 'Local Maps', 'Content Clusters', 'Schema'],
        },
        {
            'num': '04',
            'title': 'Conversion Funnels & Lead Nurturing',
            'subtitle': 'Landing pages, email & WhatsApp flows',
            'description': (
                'Dedicated campaign landing pages wired to CRM pipelines, email sequences, '
                'and automated WhatsApp follow-ups.'
            ),
            'best_for': 'Maximizing lead-to-close conversion from every campaign.',
            'tags': ['Landing Pages', 'Email Funnels', 'WhatsApp Flows', 'GA4 Tracking'],
        },
    ]

    MONTHLY_ITEMS = [
        {
            'num': '01',
            'title': 'Full-funnel campaign management',
            'description': 'Daily optimization across search, social, and remarketing channels.',
        },
        {
            'num': '02',
            'title': 'Creative & copy production',
            'description': 'Fresh ad visuals, social creatives, and conversion copy every month.',
        },
        {
            'num': '03',
            'title': 'Landing page A/B improvements',
            'description': 'Refining offers, headlines, and forms to lift conversion rates.',
        },
        {
            'num': '04',
            'title': 'Analytics & tracking hygiene',
            'description': 'Verified GA4, Tag Manager, and ad pixel conversion events.',
        },
        {
            'num': '05',
            'title': 'Monthly ROI & lead report',
            'description': 'Clear summary of spend, leads, CPL, and channel contribution.',
        },
        {
            'num': '06',
            'title': 'Direct strategist review call',
            'description': 'Monthly planning session directly with the team running your growth.',
        },
    ]

    PRICING_CARDS = [
        {
            'num': '01',
            'title': 'Channel & Funnel Audit',
            'description': (
                'Benchmarking your current website, ad accounts, SEO visibility, and competitor '
                'positioning to map the highest-ROI channels.'
            ),
        },
        {
            'num': '02',
            'title': 'Tracking & Launch Setup',
            'description': (
                'Setting up GA4, pixels, CRM/WhatsApp lead routing, and your initial campaign '
                'creatives and landing pages.'
            ),
        },
        {
            'num': '03',
            'title': 'Monthly Growth Retainer',
            'description': (
                'Fixed monthly management across your chosen channels — paid ads, social media, '
                'SEO, and conversion optimization.'
            ),
        },
    ]

    PRICING_CHECKS = [
        'All ad accounts, analytics & pixels stay 100% yours',
        'Media spend paid directly to platforms with zero markup',
        'Every creative, video & landing page is yours to keep',
        'Unified reporting across paid, organic & social leads',
    ]

    PROCESS_STEPS = [
        {
            'num': '01',
            'title': 'Audit & strategy',
            'description': (
                'We analyze your market, ideal buyer, past campaigns, and website conversion '
                'rate to build a focused 90-day growth plan.'
            ),
        },
        {
            'num': '02',
            'title': 'Funnel & creative build',
            'description': (
                'We design campaign creatives, build fast landing pages, and configure clean '
                'GA4, pixel, and CRM tracking.'
            ),
        },
        {
            'num': '03',
            'title': 'Multi-channel launch',
            'description': (
                'We launch coordinated Search, Meta, LinkedIn, and SEO initiatives tuned to '
                'capture and convert high-intent buyers.'
            ),
        },
        {
            'num': '04',
            'title': 'Optimize & compound',
            'description': (
                'Weekly creative/bid testing and monthly SEO compounding steadily lower your '
                'cost per acquisition.'
            ),
        },
    ]

    FAQ_ITEMS = [
        {
            'question': 'What is included in your Digital Marketing Services?',
            'answer': (
                'We offer full-funnel digital marketing spanning Google Ads (SEM), Meta & LinkedIn '
                'Ads, social media management, SEO, content marketing, and landing page optimization.'
            ),
        },
        {
            'question': 'Can we combine SEO and paid ads under one plan?',
            'answer': (
                'Yes. Most clients pair paid search/social for immediate lead flow with SEO and '
                'content marketing to build compounding organic traffic over time.'
            ),
        },
        {
            'question': 'Do you work with businesses outside India?',
            'answer': (
                'Yes. Alongside clients across Kerala and India, we actively serve businesses in '
                'Oman, the UAE, and 6+ countries worldwide.'
            ),
        },
        {
            'question': 'How do you track whether campaigns are actually working?',
            'answer': (
                'We configure GA4 conversion events, form/WhatsApp tracking, and UTM attribution '
                'so every report ties marketing activity to qualified inquiries.'
            ),
        },
        {
            'question': 'Is there a minimum ad budget required?',
            'answer': (
                'We recommend budgets based on your industry cost-per-click and target lead '
                'volume so campaigns have enough data to optimize effectively.'
            ),
        },
        {
            'question': 'How do we get started?',
            'answer': (
                'Share your business goals in the form below and our digital marketing team '
                'will prepare a tailored channel strategy.'
            ),
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'Digital Marketing Services | Medowa Global',
                'meta_description': (
                    'Full-funnel digital marketing services by Medowa Global — Google Ads, Meta & '
                    'LinkedIn marketing, social media, SEO, and conversion optimization.'
                ),
                'hero_kicker': 'Full-Funnel Digital Marketing',
                'hero_title_lines': ['Digital marketing', 'services'],
                'hero_lead': (
                    'Search, social media, paid acquisition, and conversion-ready landing pages '
                    'managed by one senior team — built to grow qualified leads and revenue.'
                ),
                'hero_stats': self.HERO_STATS,
                'problem_title_lines': ['Why fragmented marketing', 'stalls growth'],
                'problem_lead': (
                    'Running ads without conversion pages, or posting on social without a funnel, '
                    'wastes budget. Growth breaks in four places.'
                ),
                'problem_items': self.PROBLEM_ITEMS,
                'problem_answer': (
                    'Medowa Global unites strategy, creative, paid media, SEO, and web engineering '
                    'under one roof so every channel reinforces the next.'
                ),
                'platforms_title_lines': ['Channels built around', 'your buyer journey'],
                'platforms_lead': (
                    'We match the right mix of paid, organic, and social channels to your sales cycle.'
                ),
                'platform_items': self.PLATFORM_ITEMS,
                'monthly_items': self.MONTHLY_ITEMS,
                'pricing_title_lines': ['Clear scope, all', 'agreed upfront'],
                'pricing_lead': (
                    'A transparent 90-day channel plan and fixed monthly retainer before we begin. '
                    'No hidden media markups.'
                ),
                'pricing_cards': self.PRICING_CARDS,
                'pricing_checks': self.PRICING_CHECKS,
                'pricing_cta_label': 'Get your growth plan',
                'process_title_lines': ['How we grow your', 'pipeline, step by step'],
                'process_cta_label': 'Get a free marketing quote',
                'process_steps': self.PROCESS_STEPS,
                'faq_title_lines': ['Digital', 'marketing', 'FAQs'],
                'service_faq_items': self.FAQ_ITEMS,
            }
        )
        return context


class ContentMarketingView(TemplateView):
    """Dedicated Content Marketing service page (Growth layout)."""

    template_name = 'website/services/growth_detail.html'

    HERO_STATS = [
        {'label': 'Experience', 'value': '15', 'suffix': '+', 'note': 'Years in editorial & SEO growth'},
        {'label': 'Leads Generated', 'value': '600K', 'suffix': '+', 'note': 'Across inbound & paid funnels'},
        {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across B2B, SaaS & services'},
        {'label': 'Countries Served', 'value': '6', 'suffix': '+', 'note': 'India, Oman, GCC & global'},
    ]

    PROBLEM_ITEMS = [
        {
            'tag': 'Gap 01',
            'title': 'Generic blog posts nobody searches or trusts',
            'description': (
                'Publishing surface-level articles written without buyer research wastes time '
                'and fails to rank in Google or earn citations in AI search.'
            ),
        },
        {
            'tag': 'Gap 02',
            'title': 'Copy that explains features instead of value',
            'description': (
                'Visitors decide in seconds whether you understand their problem. Vague, '
                'jargon-heavy messaging loses high-intent buyers before they scroll.'
            ),
        },
        {
            'tag': 'Gap 03',
            'title': 'Content disconnected from SEO & funnels',
            'description': (
                'Articles without internal links, schema markup, or clear next steps bring '
                'readers who bounce instead of turning into inquiries.'
            ),
        },
        {
            'tag': 'Gap 04',
            'title': 'Inconsistent publishing & brand voice',
            'description': (
                'Sporadic posts and mismatched tones across blogs, LinkedIn, and landing pages '
                'erode brand authority over time.'
            ),
        },
    ]

    PLATFORM_ITEMS = [
        {
            'num': '01',
            'title': 'SEO & GEO Pillar Content',
            'subtitle': 'Search-backed guides & topic clusters',
            'description': (
                'In-depth, structured articles and comparison hubs engineered to rank on Google '
                'and earn direct citations inside ChatGPT and Perplexity.'
            ),
            'best_for': 'Compounding organic traffic and authority in competitive niches.',
            'tags': ['Topic Clusters', 'Search Intent', 'GEO Ready', 'Internal Linking'],
        },
        {
            'num': '02',
            'title': 'Website & Landing Page Copywriting',
            'subtitle': 'Conversion-focused brand messaging',
            'description': (
                'Clear, persuasive copy for homepages, service pages, and paid ad landing pages '
                'structured around buyer objections and proof.'
            ),
            'best_for': 'Lifting conversion rates from both organic and paid traffic.',
            'tags': ['Positioning', 'Landing Pages', 'Value Props', 'CRO Copy'],
        },
        {
            'num': '03',
            'title': 'Case Studies & Thought Leadership',
            'subtitle': 'Proof-driven B2B & LinkedIn content',
            'description': (
                'Client success stories, founder posts, and LinkedIn articles that demonstrate '
                'real capability and shorten sales cycles.'
            ),
            'best_for': 'B2B services, SaaS platforms, and high-ticket consulting.',
            'tags': ['Case Studies', 'LinkedIn Voice', 'Whitepapers', 'Social Proof'],
        },
        {
            'num': '04',
            'title': 'Campaign & Email Storytelling',
            'subtitle': 'Social scripts, newsletters & nurture flows',
            'description': (
                'Short-form video hooks, social captions, and email sequences that keep your '
                'brand top of mind until buyers are ready to convert.'
            ),
            'best_for': 'Turning leads and followers into repeat inquiries.',
            'tags': ['Video Scripts', 'Newsletters', 'Nurture Flows', 'Social Copy'],
        },
    ]

    MONTHLY_ITEMS = [
        {
            'num': '01',
            'title': 'Editorial & keyword calendar',
            'description': 'Monthly topics mapped to buyer questions, commercial intent, and AI prompts.',
        },
        {
            'num': '02',
            'title': 'Long-form SEO/GEO articles',
            'description': 'Original, researched content formatted with clean headings, FAQs, and schema.',
        },
        {
            'num': '03',
            'title': 'Conversion copy refreshes',
            'description': 'Ongoing improvements to key service and landing pages based on analytics.',
        },
        {
            'num': '04',
            'title': 'Social & LinkedIn repurposing',
            'description': 'Turning every flagship article or case study into platform-native posts.',
        },
        {
            'num': '05',
            'title': 'Performance & engagement tracking',
            'description': 'Tracking organic impressions, time on page, and assisted conversions in GA4.',
        },
        {
            'num': '06',
            'title': 'Monthly editorial review',
            'description': 'Reviewing top-performing topics and aligning next month with sales feedback.',
        },
    ]

    PRICING_CARDS = [
        {
            'num': '01',
            'title': 'Content & Messaging Audit',
            'description': (
                'Reviewing your existing pages, brand voice, competitor content gaps, and '
                'highest-opportunity search topics.'
            ),
        },
        {
            'num': '02',
            'title': 'Voice & Editorial Roadmap',
            'description': (
                'Defining tone of voice guidelines, core messaging pillars, and a 90-day '
                'publishing plan tied to revenue goals.'
            ),
        },
        {
            'num': '03',
            'title': 'Monthly Content Retainer',
            'description': (
                'Fixed monthly cadence covering SEO/GEO articles, case studies, landing copy, '
                'and social repurposing.'
            ),
        },
    ]

    PRICING_CHECKS = [
        '100% original, human-edited content tailored to your brand',
        'Every article, case study & copy asset is yours to own',
        'Built with SEO metadata, internal links & FAQ schema',
        'Direct collaboration with our strategists & writers',
    ]

    PROCESS_STEPS = [
        {
            'num': '01',
            'title': 'Research & voice',
            'description': (
                'We interview your team, study buyer objections, and map commercial keywords '
                'and AI search prompts.'
            ),
        },
        {
            'num': '02',
            'title': 'Editorial roadmap',
            'description': (
                'We lock in a clear monthly calendar covering pillar guides, landing pages, '
                'and proof assets.'
            ),
        },
        {
            'num': '03',
            'title': 'Write, design & publish',
            'description': (
                'Our writers, designers, and SEO leads produce and publish formatted, '
                'schema-ready content directly to your site.'
            ),
        },
        {
            'num': '04',
            'title': 'Repurpose & optimize',
            'description': (
                'We distribute across LinkedIn/social channels, monitor GA4 conversions, and '
                'update top performers to compound traffic.'
            ),
        },
    ]

    FAQ_ITEMS = [
        {
            'question': 'What types of content do you create?',
            'answer': (
                'We produce SEO & GEO blog articles, pillar guides, website and landing page copy, '
                'client case studies, LinkedIn thought leadership, and email/social campaign copy.'
            ),
        },
        {
            'question': 'How do you ensure the content sounds like our brand and not generic AI?',
            'answer': (
                'Every piece starts with your subject-matter insights, real customer questions, '
                'and brand voice guidelines — researched, written, and edited by our team.'
            ),
        },
        {
            'question': 'Can you publish directly to our WordPress or custom CMS?',
            'answer': (
                'Yes. We handle formatting, headings, meta titles, alt text, internal links, '
                'and schema markup directly inside WordPress or your custom website.'
            ),
        },
        {
            'question': 'How does content marketing support SEO and paid ads?',
            'answer': (
                'Strong content powers organic rankings and AI search citations while giving your '
                'paid campaigns sharper landing pages, ad hooks, and retargeting proof.'
            ),
        },
        {
            'question': 'How many pieces of content do we need each month?',
            'answer': (
                'We recommend a focused cadence based on your market competitiveness — prioritizing '
                'high-intent quality over high-volume filler.'
            ),
        },
        {
            'question': 'How do we get started?',
            'answer': (
                'Share your goals in the form below and we will review your current messaging '
                'and propose a tailored 90-day content plan.'
            ),
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'Content Marketing & Editorial Strategy | Medowa Global',
                'meta_description': (
                    'Strategic content marketing, SEO/GEO articles, conversion copywriting, and '
                    'case studies crafted by Medowa Global to build authority and drive leads.'
                ),
                'hero_kicker': 'Editorial & Conversion Content',
                'hero_title_lines': ['Content marketing', 'that converts'],
                'hero_lead': (
                    'Search-backed articles, conversion copywriting, and proof-driven case studies '
                    'crafted to earn trust, rank in search & AI answers, and turn readers into leads.'
                ),
                'hero_stats': self.HERO_STATS,
                'problem_title_lines': ['Why most business content', 'gets ignored'],
                'problem_lead': (
                    'Publishing without buyer intent or conversion structure fills a blog without '
                    'filling your pipeline. Content stalls in four places.'
                ),
                'problem_items': self.PROBLEM_ITEMS,
                'problem_answer': (
                    'We unite brand copywriters, SEO/GEO strategists, and web designers so every '
                    'piece of content builds authority and drives measurable inquiries.'
                ),
                'platforms_title_lines': ['Content formats built', 'for every stage'],
                'platforms_lead': (
                    'We combine search discovery, conversion messaging, and social proof into one cohesive system.'
                ),
                'platform_items': self.PLATFORM_ITEMS,
                'monthly_items': self.MONTHLY_ITEMS,
                'pricing_title_lines': ['Clear scope, all', 'agreed upfront'],
                'pricing_lead': (
                    'A transparent 90-day editorial roadmap and fixed monthly retainer before we start. '
                    'No fluff, no filler.'
                ),
                'pricing_cards': self.PRICING_CARDS,
                'pricing_checks': self.PRICING_CHECKS,
                'pricing_cta_label': 'Get your content plan',
                'process_title_lines': ['How we build your', 'content engine, step by step'],
                'process_cta_label': 'Get a content proposal',
                'process_steps': self.PROCESS_STEPS,
                'faq_title_lines': ['Content', 'marketing', 'FAQs'],
                'service_faq_items': self.FAQ_ITEMS,
            }
        )
        return context


class ConfiguredServiceView(TemplateView):
    """Reusable TemplateView that merges a declarative SERVICE_CONFIG dict into context."""

    SERVICE_CONFIG = {}

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(self.SERVICE_CONFIG)
        return context


# ==========================================================================
# Discipline 03: Intelligent Systems & Automation (Growth Layout)
# ==========================================================================

class AiAutomationsView(ConfiguredServiceView):
    """Dedicated AI Automations service page."""

    template_name = 'website/services/growth_detail.html'
    SERVICE_CONFIG = {
        'page_title': 'AI Automations & Business Workflows | Medowa Global',
        'meta_description': (
            'End-to-end AI automations connecting your CRM, marketing tools, WhatsApp, and '
            'internal reporting — built by Medowa Global.'
        ),
        'hero_kicker': 'Intelligent Workflow Engineering',
        'hero_title_lines': ['AI automations', 'built to scale'],
        'hero_lead': (
            'Eliminate repetitive copy-paste work across your CRM, email, WhatsApp, invoicing, '
            'and reporting with reliable AI-powered workflows.'
        ),
        'hero_stats': [
            {'label': 'Manual Work Saved', 'value': '70', 'suffix': '%', 'note': 'Average team hours reclaimed'},
            {'label': 'Response Speed', 'value': '<1', 'suffix': 'm', 'note': 'Instant lead routing & follow-up'},
            {'label': 'Reliability', 'value': '24/7', 'note': 'Monitored automated pipelines'},
            {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
        ],
        'problem_title_lines': ['Where manual operations', 'slow your team down'],
        'problem_lead': (
            'Growing teams lose hours every day to disconnected tools, slow lead handoffs, '
            'and brittle spreadsheets. Operations stall in four places.'
        ),
        'problem_items': [
            {
                'tag': 'Bottleneck 01',
                'title': 'Leads sitting uncontacted for hours',
                'description': 'Website forms and ad leads wait in inboxes instead of triggering instant CRM records and WhatsApp follow-ups.',
            },
            {
                'tag': 'Bottleneck 02',
                'title': 'Copy-pasting between disconnected apps',
                'description': 'Sales, finance, and operations re-enter the same customer data across CRMs, sheets, and billing tools.',
            },
            {
                'tag': 'Bottleneck 03',
                'title': 'Unstructured documents & emails',
                'description': 'Teams manually read, summarize, and route inquiries, invoices, and support tickets one by one.',
            },
            {
                'tag': 'Bottleneck 04',
                'title': 'No alerts when workflows fail',
                'description': 'Fragile no-code zaps break silently without retries, logging, or ownership.',
            },
        ],
        'problem_answer': (
            'We design, engineer, and monitor production-grade AI automations wired directly '
            'into your CRM, APIs, and team notifications.'
        ),
        'platforms_title_lines': ['Automation systems built', 'around your stack'],
        'platforms_lead': 'We connect the tools your team already uses with clean APIs, AI reasoning, and error handling.',
        'platform_items': [
            {
                'num': '01',
                'title': 'CRM & Lead Pipeline Automation',
                'subtitle': 'Instant capture, enrichment & routing',
                'description': 'Sync website forms, Meta/Google lead ads, and WhatsApp inquiries straight into your CRM with automated scoring.',
                'best_for': 'Sales teams wanting sub-minute lead response times.',
                'tags': ['HubSpot / Zoho', 'Lead Scoring', 'Auto Assignment', 'Alerts'],
            },
            {
                'num': '02',
                'title': 'AI Document & Inbox Triage',
                'subtitle': 'LLM classification, extraction & summaries',
                'description': 'Automatically extract data from PDFs, invoices, and emails, summarize intent, and route tasks to the right owner.',
                'best_for': 'Operations, finance, and customer support teams.',
                'tags': ['LLM Extraction', 'PDF Parsing', 'Smart Triage', 'Summaries'],
            },
            {
                'num': '03',
                'title': 'Marketing & Reporting Sync',
                'subtitle': 'Attribution & executive digests',
                'description': 'Pull daily spend, leads, and revenue metrics into automated Slack, WhatsApp, or dashboard summaries.',
                'best_for': 'Founders and marketing leads tracking daily ROI.',
                'tags': ['GA4 & Ads Sync', 'Daily Digests', 'Webhooks', 'BI Sync'],
            },
            {
                'num': '04',
                'title': 'Onboarding & Billing Workflows',
                'subtitle': 'Zero-touch client handoffs',
                'description': 'Trigger welcome emails, contract/invoice generation, project boards, and team notifications on deal close.',
                'best_for': 'Agencies, SaaS, and B2B service companies.',
                'tags': ['Onboarding', 'Invoicing', 'Project Sync', 'Notifications'],
            },
        ],
        'monthly_items': [
            {'num': '01', 'title': 'Pipeline uptime monitoring', 'description': 'Proactive error alerts and automatic retry handling across workflows.'},
            {'num': '02', 'title': 'Prompt & model tuning', 'description': 'Refining AI classification and extraction accuracy as edge cases appear.'},
            {'num': '03', 'title': 'API & webhook maintenance', 'description': 'Keeping third-party CRM, WhatsApp, and payment connectors up to date.'},
            {'num': '04', 'title': 'New workflow additions', 'description': 'Adding new triggers and automations as your team processes evolve.'},
            {'num': '05', 'title': 'Usage & cost optimization', 'description': 'Keeping LLM token usage and execution times lean and predictable.'},
            {'num': '06', 'title': 'Monthly ops review', 'description': 'Reviewing hours saved, execution volume, and next automation targets.'},
        ],
        'pricing_title_lines': ['Clear scope, all', 'agreed upfront'],
        'pricing_lead': 'Fixed-scope workflow delivery with optional ongoing monitoring and optimization.',
        'pricing_cards': [
            {'num': '01', 'title': 'Workflow Audit', 'description': 'Mapping your manual bottlenecks, tool stack, and highest-ROI automation opportunities.'},
            {'num': '02', 'title': 'Build & Integration', 'description': 'Fixed-price engineering, testing, error handling, and team training for your workflows.'},
            {'num': '03', 'title': 'Managed Ops Support', 'description': 'Optional monthly monitoring, API maintenance, and continuous workflow expansion.'},
        ],
        'pricing_checks': [
            'Workflows run on accounts & infrastructure you own',
            'Built with retries, logging & human-in-the-loop fallbacks',
            'Clear documentation for every trigger and API key',
            'Direct collaboration with our automation engineers',
        ],
        'pricing_cta_label': 'Get your automation plan',
        'process_title_lines': ['How we automate your', 'operations, step by step'],
        'process_cta_label': 'Get an automation quote',
        'process_steps': [
            {'num': '01', 'title': 'Workflow mapping', 'description': 'We audit repetitive tasks, data flows, and APIs to prioritize high-impact automations.'},
            {'num': '02', 'title': 'Architecture & guardrails', 'description': 'We design clean webhooks, LLM prompts, and fallback rules before building.'},
            {'num': '03', 'title': 'Build & test', 'description': 'We implement and stress-test every integration with real edge-case data.'},
            {'num': '04', 'title': 'Deploy & monitor', 'description': 'We launch to production with alerting, documentation, and team handover.'},
        ],
        'faq_title_lines': ['AI automation', 'FAQs'],
        'service_faq_items': [
            {'question': 'What tools and CRMs can you automate?', 'answer': 'We integrate WordPress, custom Django apps, HubSpot, Zoho, Google Workspace, WhatsApp Business API, Slack, payment gateways, and REST APIs.'},
            {'question': 'What happens if an AI step or API fails?', 'answer': 'We build retry logic, validation checks, and fallback notifications so nothing drops silently.'},
            {'question': 'Do we own the workflows and prompts?', 'answer': 'Yes. Everything runs in your cloud or n8n instance with full ownership and documentation.'},
            {'question': 'How fast can we launch our first automation?', 'answer': 'Most focused CRM, lead-routing, or document workflows go live within 1 to 3 weeks.'},
        ],
    }


class AgenticAiView(ConfiguredServiceView):
    """Dedicated Agentic AI service page."""

    template_name = 'website/services/growth_detail.html'
    SERVICE_CONFIG = {
        'page_title': 'Agentic AI Systems & Autonomous Agents | Medowa Global',
        'meta_description': (
            'Custom Agentic AI systems engineered by Medowa Global — multi-step AI agents '
            'with tool calling, RAG memory, and human-in-the-loop guardrails.'
        ),
        'hero_kicker': 'Autonomous Multi-Step AI',
        'hero_title_lines': ['Agentic AI', 'for your team'],
        'hero_lead': (
            'Purpose-built AI agents that research, reason, call your APIs, update your CRM, '
            'and execute multi-step workflows with strict guardrails.'
        ),
        'hero_stats': [
            {'label': 'Execution Mode', 'value': 'Multi', 'suffix': '-Step', 'note': 'Tool calling & reasoning loops'},
            {'label': 'Knowledge Grounding', 'value': 'RAG', 'note': 'Trained on your verified docs'},
            {'label': 'Availability', 'value': '24/7', 'note': 'Autonomous & monitored'},
            {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
        ],
        'problem_title_lines': ['Why basic chat prompts', 'hit a wall'],
        'problem_lead': (
            'A simple prompt box cannot check live inventory, qualify leads against CRM rules, '
            'or complete multi-step tasks reliably. Basic AI breaks in four places.'
        ),
        'problem_items': [
            {'tag': 'Limit 01', 'title': 'No access to live business tools', 'description': 'Generic chatbots cannot query your database, check order status, or book calendar slots.'},
            {'tag': 'Limit 02', 'title': 'Hallucinations without grounded data', 'description': 'Unconstrained models invent policies or pricing instead of citing your verified knowledge base.'},
            {'tag': 'Limit 03', 'title': 'Single-turn answers, zero follow-through', 'description': 'Teams still have to copy outputs manually into emails, tickets, or CRMs.'},
            {'tag': 'Limit 04', 'title': 'Missing approval & audit controls', 'description': 'Businesses need clear permission boundaries and human escalation on sensitive actions.'},
        ],
        'problem_answer': (
            'We engineer tool-equipped Agentic AI systems grounded in your data, wired to your '
            'APIs, and governed by clear approval rules.'
        ),
        'platforms_title_lines': ['Agentic capabilities', 'built for real work'],
        'platforms_lead': 'Each agent is scoped to a clear business role with defined tools, memory, and escalation paths.',
        'platform_items': [
            {
                'num': '01',
                'title': 'Sales Qualification & Concierge Agents',
                'subtitle': 'Research, qualify & book meetings',
                'description': 'Agents that answer buyer questions from your docs, qualify budget/timeline, and book directly into your calendar.',
                'best_for': 'B2B services, SaaS, real estate, and high-ticket sales.',
                'tags': ['Lead Qualification', 'Calendar API', 'CRM Sync', 'Multi-Channel'],
            },
            {
                'num': '02',
                'title': 'Operations & Research Agents',
                'subtitle': 'Data gathering, synthesis & reporting',
                'description': 'Multi-step agents that pull data across spreadsheets, APIs, and web sources into structured briefs.',
                'best_for': 'Analysts, agencies, and executive operations.',
                'tags': ['Tool Calling', 'Structured Output', 'API Queries', 'Briefs'],
            },
            {
                'num': '03',
                'title': 'Support & Ticket Resolution Agents',
                'subtitle': 'RAG knowledge + action execution',
                'description': 'Support agents that verify customer status, resolve routine requests via API, and escalate edge cases cleanly.',
                'best_for': 'SaaS products, ecommerce, and service portals.',
                'tags': ['RAG Memory', 'Order Lookup', 'Escalation', '24/7 Support'],
            },
            {
                'num': '04',
                'title': 'Human-in-the-Loop Guardrails',
                'subtitle': 'Permissions, evals & audit logs',
                'description': 'Strict tool schemas, confidence thresholds, and approval checkpoints before any high-impact action runs.',
                'best_for': 'Teams requiring enterprise reliability and compliance.',
                'tags': ['Guardrails', 'Audit Logs', 'Approval Flows', 'Evals'],
            },
        ],
        'monthly_items': [
            {'num': '01', 'title': 'Evaluation & accuracy checks', 'description': 'Testing agent responses against real transcripts and edge cases.'},
            {'num': '02', 'title': 'Knowledge base syncing', 'description': 'Keeping RAG vector indexes updated as pricing and docs change.'},
            {'num': '03', 'title': 'Tool & API maintenance', 'description': 'Ensuring CRM, calendar, and webhook integrations stay healthy.'},
            {'num': '04', 'title': 'Guardrail & prompt tuning', 'description': 'Tightening tone, policy adherence, and escalation accuracy.'},
            {'num': '05', 'title': 'Token & latency optimization', 'description': 'Routing tasks across fast and reasoning models efficiently.'},
            {'num': '06', 'title': 'Monthly performance review', 'description': 'Tracking resolution rate, qualified leads, and time saved.'},
        ],
        'pricing_title_lines': ['Clear scope, all', 'agreed upfront'],
        'pricing_lead': 'Fixed-milestone agent engineering with transparent model/API usage.',
        'pricing_cards': [
            {'num': '01', 'title': 'Use-Case & Data Audit', 'description': 'Scoping agent tools, knowledge sources, guardrails, and success metrics.'},
            {'num': '02', 'title': 'Agent & API Build', 'description': 'Engineering the agent loop, RAG index, tool connectors, and evaluation suite.'},
            {'num': '03', 'title': 'Monitoring & Evals', 'description': 'Ongoing accuracy monitoring, knowledge sync, and capability expansion.'},
        ],
        'pricing_checks': [
            'Runs on your own API keys & cloud infrastructure',
            'Strict tool permissions & human-in-the-loop escalation',
            'Grounded in your verified company documentation',
            'Full logging and evaluation visibility',
        ],
        'pricing_cta_label': 'Scope your AI agent',
        'process_title_lines': ['How we build reliable', 'AI agents, step by step'],
        'process_cta_label': 'Get an Agentic AI quote',
        'process_steps': [
            {'num': '01', 'title': 'Role & tool scoping', 'description': 'We define what the agent owns, which APIs it can call, and when it escalates to humans.'},
            {'num': '02', 'title': 'RAG & guardrails', 'description': 'We index your verified docs and lock down strict input/output schemas.'},
            {'num': '03', 'title': 'Agent engineering', 'description': 'We build the multi-step reasoning loop, tool connectors, and CRM/WhatsApp hooks.'},
            {'num': '04', 'title': 'Eval & launch', 'description': 'We stress-test against real scenarios before deploying with live monitoring.'},
        ],
        'faq_title_lines': ['Agentic AI', 'FAQs'],
        'service_faq_items': [
            {'question': 'How is Agentic AI different from a standard chatbot?', 'answer': 'A standard chatbot only replies with text, whereas an Agentic AI system can plan multi-step actions, query APIs, update your CRM, and trigger workflows.'},
            {'question': 'How do you prevent AI hallucinations?', 'answer': 'We ground agents in verified RAG knowledge bases, enforce structured tool schemas, and route uncertain cases to human approval.'},
            {'question': 'Can an agent integrate with our existing software?', 'answer': 'Yes. We connect agents to Django/REST APIs, WordPress, CRMs, calendars, and WhatsApp.'},
            {'question': 'How long does it take to build an Agentic AI system?', 'answer': 'Focused single-role agents typically launch in 3 to 5 weeks.'},
        ],
    }


class N8nWorkflowsView(ConfiguredServiceView):
    """Dedicated n8n Workflows service page."""

    template_name = 'website/services/growth_detail.html'
    SERVICE_CONFIG = {
        'page_title': 'n8n Workflow Automation & Integrations | Medowa Global',
        'meta_description': (
            'Custom n8n workflow development, self-hosted setup, webhook pipelines, and AI '
            'nodes engineered by Medowa Global.'
        ),
        'hero_kicker': 'n8n Engineering & Integrations',
        'hero_title_lines': ['n8n workflows', 'engineered right'],
        'hero_lead': (
            'Self-hosted or cloud n8n pipelines connecting your website, CRM, WhatsApp, '
            'AI models, and billing tools without per-task SaaS bloat.'
        ),
        'hero_stats': [
            {'label': 'Hosting Control', 'value': '100', 'suffix': '%', 'note': 'Self-hosted or n8n Cloud'},
            {'label': 'Integrations', 'value': '400', 'suffix': '+', 'note': 'Native nodes + custom HTTP/JS'},
            {'label': 'Error Handling', 'value': 'Built', 'suffix': '-In', 'note': 'Retries & alert branches'},
            {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
        ],
        'problem_title_lines': ['Why DIY automations', 'break at scale'],
        'problem_lead': (
            'Rising Zapier bills, rate limits, and silent webhook failures stall growing teams. '
            'Workflows break in four places.'
        ),
        'problem_items': [
            {'tag': 'Issue 01', 'title': 'Expensive per-task SaaS pricing', 'description': 'Simple multi-step automations become costly as lead and order volumes grow.'},
            {'tag': 'Issue 02', 'title': 'No custom code when APIs get tricky', 'description': 'Off-the-shelf connectors struggle with pagination, auth signatures, or custom payloads.'},
            {'tag': 'Issue 03', 'title': 'Silent failures & lost webhooks', 'description': 'Without dead-letter handling and error workflows, missed leads go unnoticed.'},
            {'tag': 'Issue 04', 'title': 'Data privacy across third-party clouds', 'description': 'Businesses need full control over where customer data is processed and stored.'},
        ],
        'problem_answer': (
            'We deploy secure n8n instances and engineer modular, error-handled workflows '
            'combining native nodes, JavaScript/Python logic, and AI.'
        ),
        'platforms_title_lines': ['What we build', 'inside n8n'],
        'platforms_lead': 'From self-hosted VPS deployment to complex multi-branch API and AI orchestrations.',
        'platform_items': [
            {
                'num': '01',
                'title': 'Self-Hosted n8n Infrastructure',
                'subtitle': 'Docker, SSL, backups & queue mode',
                'description': 'Production n8n deployment on your cloud server with worker scaling, SSL, credentials encryption, and automated backups.',
                'best_for': 'Teams wanting unlimited executions and full data ownership.',
                'tags': ['Docker / VPS', 'Queue Mode', 'SSL & Auth', 'Backups'],
            },
            {
                'num': '02',
                'title': 'Lead & CRM Orchestration',
                'subtitle': 'Webhooks, enrichment & instant routing',
                'description': 'Capture leads from forms, Meta/Google ads, and WhatsApp, enrich records, and sync cleanly with your CRM.',
                'best_for': 'Sales and marketing teams scaling inbound velocity.',
                'tags': ['Webhooks', 'CRM Sync', 'WhatsApp', 'Deduplication'],
            },
            {
                'num': '03',
                'title': 'AI & LangChain Nodes in n8n',
                'subtitle': 'Classification, drafting & RAG flows',
                'description': 'Combine OpenAI/Gemini nodes with structured JSON outputs to triage tickets, summarize calls, and draft replies.',
                'best_for': 'Operations and support teams automating knowledge work.',
                'tags': ['AI Nodes', 'Structured JSON', 'Vector Store', 'Triage'],
            },
            {
                'num': '04',
                'title': 'Custom HTTP & Code Nodes',
                'subtitle': 'Any REST/GraphQL API connected',
                'description': 'When no native node exists, we write clean JavaScript/HTTP modules for custom ERPs, payment gateways, and portals.',
                'best_for': 'Businesses with bespoke internal software.',
                'tags': ['REST APIs', 'Custom JS', 'OAuth2', 'Error Workflows'],
            },
        ],
        'monthly_items': [
            {'num': '01', 'title': 'Server & n8n updates', 'description': 'Keeping your self-hosted n8n instance patched and backed up.'},
            {'num': '02', 'title': 'Error workflow monitoring', 'description': 'Immediate triage and replay if an external API goes down.'},
            {'num': '03', 'title': 'New node & API additions', 'description': 'Adding new branches and integrations as your business grows.'},
            {'num': '04', 'title': 'Credential & token health', 'description': 'Maintaining OAuth refreshes and webhook security signatures.'},
            {'num': '05', 'title': 'Execution speed tuning', 'description': 'Optimizing batching and sub-workflows for clean performance.'},
            {'num': '06', 'title': 'Monthly automation check-in', 'description': 'Reviewing reliability and next high-ROI processes to connect.'},
        ],
        'pricing_title_lines': ['Clear scope, all', 'agreed upfront'],
        'pricing_lead': 'Fixed-price n8n setup and workflow engineering with zero per-task markups.',
        'pricing_cards': [
            {'num': '01', 'title': 'n8n Server Setup', 'description': 'Hardened Docker deployment, SSL, Postgres/Redis queue setup, and backup routines.'},
            {'num': '02', 'title': 'Workflow Build', 'description': 'Custom-built, documented n8n workflows with error branches and test payloads.'},
            {'num': '03', 'title': 'Ongoing Support', 'description': 'Optional monthly care for updates, monitoring, and new workflow iterations.'},
        ],
        'pricing_checks': [
            '100% ownership of your n8n server and JSON workflows',
            'Zero per-execution SaaS tax on self-hosted builds',
            'Dedicated error-handling & alert workflows included',
            'Clean documentation for your internal team',
        ],
        'pricing_cta_label': 'Get your n8n plan',
        'process_title_lines': ['How we ship your', 'n8n workflows, step by step'],
        'process_cta_label': 'Get an n8n quote',
        'process_steps': [
            {'num': '01', 'title': 'API & trigger audit', 'description': 'We map all source triggers, target APIs, rate limits, and data transformations.'},
            {'num': '02', 'title': 'Instance & auth setup', 'description': 'We provision or audit your n8n workspace and configure encrypted credentials.'},
            {'num': '03', 'title': 'Modular workflow build', 'description': 'We build clean sub-workflows with custom code nodes and error handlers.'},
            {'num': '04', 'title': 'Stress-test & handover', 'description': 'We validate edge cases, set up failure alerts, and hand over JSON exports & docs.'},
        ],
        'faq_title_lines': ['n8n workflow', 'FAQs'],
        'service_faq_items': [
            {'question': 'Should we self-host n8n or use n8n Cloud?', 'answer': 'Self-hosting on a small VPS gives you unlimited executions and full data control at a fraction of the cost; n8n Cloud is great if you prefer zero server management. We support both.'},
            {'question': 'Can you migrate our existing Zapier or Make scenarios to n8n?', 'answer': 'Yes. We rebuild Zapier/Make workflows cleanly in n8n while improving reliability and cutting monthly SaaS costs.'},
            {'question': 'Can n8n connect to our custom Django/ERP backend?', 'answer': 'Yes. Using HTTP Request, Webhook, and custom JS nodes we connect n8n to virtually any API.'},
            {'question': 'How long does it take to build n8n workflows?', 'answer': 'Initial setup and core workflows typically launch in 1 to 2 weeks.'},
        ],
    }


class WhatsappAutomationView(ConfiguredServiceView):
    """Dedicated WhatsApp Automation service page."""

    template_name = 'website/services/growth_detail.html'
    SERVICE_CONFIG = {
        'page_title': 'WhatsApp Business Automation | Medowa Global',
        'meta_description': (
            'Official WhatsApp Business API automation, instant lead qualification, booking flows, '
            'and CRM sync engineered by Medowa Global.'
        ),
        'hero_kicker': 'Official WhatsApp Business API',
        'hero_title_lines': ['WhatsApp', 'automation'],
        'hero_lead': (
            'Respond to every inquiry in seconds, qualify leads automatically, book appointments, '
            'and sync conversations straight into your CRM on the channel your buyers use most.'
        ),
        'hero_stats': [
            {'label': 'First Response', 'value': '<5', 'suffix': 's', 'note': 'Instant automated reply 24/7'},
            {'label': 'Open Rate', 'value': '90', 'suffix': '%+', 'note': 'Far higher than email follow-ups'},
            {'label': 'API Compliance', 'value': 'Official', 'note': 'Meta WhatsApp Business API'},
            {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across India, Oman & GCC'},
        ],
        'problem_title_lines': ['Why manual WhatsApp', 'loses hot leads'],
        'problem_lead': (
            'Customers message on WhatsApp expecting an immediate answer. Relying on a single '
            'phone or delayed manual replies breaks conversions in four places.'
        ),
        'problem_items': [
            {'tag': 'Leak 01', 'title': 'Slow replies after hours & weekends', 'description': 'Leads from Meta/Google ads cool down within minutes if nobody replies right away.'},
            {'tag': 'Leak 02', 'title': 'Conversations trapped on one staff phone', 'description': 'Leads, quotes, and follow-ups are lost in personal chat history with zero team visibility.'},
            {'tag': 'Leak 03', 'title': 'No structured lead qualification', 'description': 'Sales reps spend hours asking the same basic budget, location, and requirement questions.'},
            {'tag': 'Leak 04', 'title': 'Missed appointment & payment reminders', 'description': 'Manual follow-ups are forgotten, leading to no-shows and stalled deals.'},
        ],
        'problem_answer': (
            'We build compliant WhatsApp Business API flows with AI qualification, booking, '
            'CRM sync, and seamless human agent takeover.'
        ),
        'platforms_title_lines': ['WhatsApp flows built', 'for conversion'],
        'platforms_lead': 'Designed around your sales cycle, booking calendar, and regional audience.',
        'platform_items': [
            {
                'num': '01',
                'title': 'Click-to-WhatsApp Ad Funnels',
                'subtitle': 'Instant qualification from Meta & Google',
                'description': 'Greet ad leads immediately, capture name/service/city, and route qualified prospects to sales.',
                'best_for': 'Clinics, real estate, education, and local service brands.',
                'tags': ['Click-to-WhatsApp', 'Lead Capture', 'UTM Tracking', 'CRM Sync'],
            },
            {
                'num': '02',
                'title': 'AI-Assisted Q&A & Booking',
                'subtitle': '24/7 answers + calendar scheduling',
                'description': 'Answer service, pricing, and location questions from your verified docs and confirm appointment slots.',
                'best_for': 'Healthcare, hospitality, coworking, and consultations.',
                'tags': ['AI Assistant', 'Slot Booking', 'Reminders', 'Multilingual'],
            },
            {
                'num': '03',
                'title': 'Order, Invoice & Status Alerts',
                'subtitle': 'Automated transactional templates',
                'description': 'Send approved WhatsApp template updates for order confirmations, renewals, and support tickets.',
                'best_for': 'Ecommerce stores, SaaS, and subscription businesses.',
                'tags': ['Template Messages', 'Order Alerts', 'Webhooks', 'n8n / API'],
            },
            {
                'num': '04',
                'title': 'Multi-Agent Team Inbox & CRM',
                'subtitle': 'Clean handoff from bot to human',
                'description': 'Assign chats to the right team member with full context, tags, and CRM deal history.',
                'best_for': 'Growing sales and support teams.',
                'tags': ['Team Inbox', 'Human Handoff', 'Tagging', 'Analytics'],
            },
        ],
        'monthly_items': [
            {'num': '01', 'title': 'Template approval & compliance', 'description': 'Managing Meta message templates and quality rating health.'},
            {'num': '02', 'title': 'Flow & AI prompt tuning', 'description': 'Refining qualification questions and answers from real chats.'},
            {'num': '03', 'title': 'CRM & ad webhook sync', 'description': 'Keeping Click-to-WhatsApp attribution and CRM pipelines synced.'},
            {'num': '04', 'title': 'Broadcast campaign setup', 'description': 'Opt-in segmented broadcasts for launches and offers.'},
            {'num': '05', 'title': 'Conversion & reply reporting', 'description': 'Tracking leads qualified, bookings confirmed, and response times.'},
            {'num': '06', 'title': 'Monthly optimization call', 'description': 'Reviewing chat drop-offs and improving completion rates.'},
        ],
        'pricing_title_lines': ['Clear scope, all', 'agreed upfront'],
        'pricing_lead': 'Official WhatsApp API setup, flow engineering, and transparent Meta conversation billing.',
        'pricing_cards': [
            {'num': '01', 'title': 'API & Number Verification', 'description': 'Meta Business verification, WABA setup, and official template approvals.'},
            {'num': '02', 'title': 'Flow & CRM Build', 'description': 'Fixed-price build for qualification flows, AI Q&A, booking, and CRM/n8n sync.'},
            {'num': '03', 'title': 'Monthly Care & Scaling', 'description': 'Ongoing flow optimization, template management, and campaign support.'},
        ],
        'pricing_checks': [
            'Official Meta WhatsApp Business API (zero ban risk)',
            'Your WhatsApp Business account & data stay 100% yours',
            'Instant human takeover whenever a rep steps in',
            'Direct integration with your website, ads & CRM',
        ],
        'pricing_cta_label': 'Get your WhatsApp plan',
        'process_title_lines': ['How we launch your', 'WhatsApp system, step by step'],
        'process_cta_label': 'Get a WhatsApp automation quote',
        'process_steps': [
            {'num': '01', 'title': 'API & template setup', 'description': 'We configure your official WhatsApp Business API and submit initial message templates.'},
            {'num': '02', 'title': 'Conversation design', 'description': 'We script natural greeting, qualification, booking, and escalation paths.'},
            {'num': '03', 'title': 'CRM & AI wiring', 'description': 'We connect your website, Meta ads, AI knowledge base, and CRM via n8n/APIs.'},
            {'num': '04', 'title': 'Test & go live', 'description': 'We test every branch end-to-end and train your team on the shared inbox.'},
        ],
        'faq_title_lines': ['WhatsApp', 'automation', 'FAQs'],
        'service_faq_items': [
            {'question': 'Do you use the official WhatsApp Business API?', 'answer': 'Yes. We exclusively build on the official Meta WhatsApp Business API so your number stays compliant and reliable.'},
            {'question': 'Can a human agent take over the chat anytime?', 'answer': 'Yes. The automation handles initial Q&A and qualification, and hands off seamlessly to your team inbox when needed.'},
            {'question': 'Can it connect with our Meta ads and website forms?', 'answer': 'Yes. Click-to-WhatsApp ads and website inquiries trigger instant flows with full UTM tracking.'},
            {'question': 'How fast can WhatsApp automation go live?', 'answer': 'Once Meta Business verification is ready, flows typically launch within 1 to 2 weeks.'},
        ],
    }


class AiChatbotsView(ConfiguredServiceView):
    """Dedicated AI Chatbots service page."""

    template_name = 'website/services/growth_detail.html'
    SERVICE_CONFIG = {
        'page_title': 'Custom AI Chatbots (RAG & Lead Qualification) | Medowa Global',
        'meta_description': (
            'Custom-trained AI chatbots for websites, SaaS, and WhatsApp — 24/7 customer '
            'support, RAG knowledge retrieval, and lead booking by Medowa Global.'
        ),
        'hero_kicker': 'Conversational AI Assistants',
        'hero_title_lines': ['AI chatbots', 'trained on you'],
        'hero_lead': (
            'Custom RAG-powered AI assistants for your website and WhatsApp that answer '
            'accurately from your docs, qualify visitors, and book calls 24/7.'
        ),
        'hero_stats': [
            {'label': 'Availability', 'value': '24/7', 'note': 'Instant answers in every timezone'},
            {'label': 'Grounding', 'value': 'RAG', 'note': 'Trained on your verified content'},
            {'label': 'Lead Capture', 'value': 'CRM', 'suffix': '-Ready', 'note': 'Synced to email, CRM & WhatsApp'},
            {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
        ],
        'problem_title_lines': ['Why visitors leave', 'without asking'],
        'problem_lead': (
            'Static contact forms and rigid rule-based chat widgets frustrate buyers. '
            'Website engagement drops in four places.'
        ),
        'problem_items': [
            {'tag': 'Gap 01', 'title': 'Buyers have specific pre-sales questions', 'description': 'Visitors leave when they cannot quickly confirm pricing fit, timelines, or compatibility.'},
            {'tag': 'Gap 02', 'title': 'Rigid button-only bots feel broken', 'description': 'Scripted decision trees force users into dead ends instead of understanding natural questions.'},
            {'tag': 'Gap 03', 'title': 'Repetitive support tickets', 'description': 'Your team answers the same onboarding, policy, and status questions every single day.'},
            {'tag': 'Gap 04', 'title': 'Chats that never reach your CRM', 'description': 'Without structured lead capture and booking links, conversations end without pipeline.'},
        ],
        'problem_answer': (
            'We build custom-branded AI chatbots grounded in your knowledge base, styled to match '
            'your site, and wired into your CRM and calendar.'
        ),
        'platforms_title_lines': ['Chatbot systems built', 'for real conversions'],
        'platforms_lead': 'Fast, accurate, and tailored to your brand tone and business rules.',
        'platform_items': [
            {
                'num': '01',
                'title': 'Website Sales & Lead Assistants',
                'subtitle': 'Qualify visitors & book calls',
                'description': 'Answer product/service questions accurately, collect project scope, and schedule consultations.',
                'best_for': 'B2B agencies, SaaS, clinics, and high-value services.',
                'tags': ['Lead Qualification', 'Call Booking', 'Brand Tone', 'CRM Sync'],
            },
            {
                'num': '02',
                'title': 'RAG Support & Onboarding Bots',
                'subtitle': 'Trained on your help docs & PDFs',
                'description': 'Retrieve verified answers from documentation, FAQs, and manuals with source-grounded accuracy.',
                'best_for': 'SaaS products, ecommerce, and training institutes.',
                'tags': ['RAG Index', 'PDF / Docs', '24/7 Support', 'Escalation'],
            },
            {
                'num': '03',
                'title': 'Multilingual Assistants',
                'subtitle': 'English, Arabic, Malayalam & more',
                'description': 'Converse naturally with regional and international audiences across India, Oman, and global markets.',
                'best_for': 'Multi-region businesses serving diverse buyers.',
                'tags': ['Multilingual', 'Regional UX', '24/7 Coverage', 'Natural Tone'],
            },
            {
                'num': '04',
                'title': 'Custom Widget & API Integration',
                'subtitle': 'Built to match your UI',
                'description': 'Lightweight, fast-loading chat UI tailored to your design system with zero third-party clutter.',
                'best_for': 'Brands wanting a seamless, premium website experience.',
                'tags': ['Custom UI', 'Fast Load', 'Analytics', 'Human Handoff'],
            },
        ],
        'monthly_items': [
            {'num': '01', 'title': 'Knowledge base re-indexing', 'description': 'Refreshing embeddings whenever your pages, pricing, or docs update.'},
            {'num': '02', 'title': 'Transcript & gap review', 'description': 'Spotting unanswered buyer questions and improving responses.'},
            {'num': '03', 'title': 'Prompt & guardrail tuning', 'description': 'Keeping tone sharp and responses strictly within policy.'},
            {'num': '04', 'title': 'CRM & booking maintenance', 'description': 'Ensuring captured leads and calendar links stay reliable.'},
            {'num': '05', 'title': 'Model & cost optimization', 'description': 'Tuning response speed and API token efficiency.'},
            {'num': '06', 'title': 'Monthly insights report', 'description': 'Summary of top visitor questions, leads captured, and deflection rate.'},
        ],
        'pricing_title_lines': ['Clear scope, all', 'agreed upfront'],
        'pricing_lead': 'Fixed-price chatbot build and customization with transparent API usage.',
        'pricing_cards': [
            {'num': '01', 'title': 'Knowledge & Flow Setup', 'description': 'Curating your docs, FAQs, tone guidelines, and lead-qualification fields.'},
            {'num': '02', 'title': 'Custom Bot & UI Build', 'description': 'RAG pipeline, custom-styled widget, CRM/WhatsApp wiring, and QA testing.'},
            {'num': '03', 'title': 'Monthly Care & Tuning', 'description': 'Optional ongoing transcript review, doc syncing, and accuracy tuning.'},
        ],
        'pricing_checks': [
            'Trained strictly on your approved content & policies',
            'Seamless escalation to email, WhatsApp, or live support',
            'Lightweight widget that protects Core Web Vitals',
            'Full visibility into chat transcripts and captured leads',
        ],
        'pricing_cta_label': 'Get your AI chatbot plan',
        'process_title_lines': ['How we launch your', 'AI chatbot, step by step'],
        'process_cta_label': 'Get an AI chatbot quote',
        'process_steps': [
            {'num': '01', 'title': 'Content & goal audit', 'description': 'We gather your service docs, FAQs, and qualification goals.'},
            {'num': '02', 'title': 'RAG & guardrails', 'description': 'We index your knowledge base and define strict policy boundaries.'},
            {'num': '03', 'title': 'Custom UI & CRM sync', 'description': 'We embed a fast, branded widget and connect lead/booking webhooks.'},
            {'num': '04', 'title': 'Test & refine', 'description': 'We test dozens of real buyer prompts before launch and monitor live chats.'},
        ],
        'faq_title_lines': ['AI chatbot', 'FAQs'],
        'service_faq_items': [
            {'question': 'Will the chatbot slow down our website?', 'answer': 'No. We load the chat interface asynchronously so your Core Web Vitals and initial page speed stay fast.'},
            {'question': 'Can it work on WordPress and custom websites?', 'answer': 'Yes. Our chatbots embed cleanly into WordPress, Django, React, and Shopify sites.'},
            {'question': 'What if the bot does not know an answer?', 'answer': 'It is instructed never to guess — it politely collects the visitor contact details and routes the question to your team.'},
            {'question': 'How long does it take to build?', 'answer': 'Most custom RAG chatbots launch within 2 to 3 weeks.'},
        ],
    }


# ==========================================================================
# Discipline 04: Digital Experience & Design (Visual Showcase Layout)
# ==========================================================================

class UiUxDesignView(ConfiguredServiceView):
    """Dedicated UI/UX Design service page."""

    template_name = 'website/services/detail.html'
    SERVICE_CONFIG = {
        'page_title': 'UI/UX Design & Product Interfaces | Medowa Global',
        'meta_description': (
            'Conversion-focused UI/UX design, web & mobile app interfaces, and scalable '
            'design systems crafted by Medowa Global.'
        ),
        'hero_kicker': 'Interface & Product Design',
        'hero_title_lines': ['UI/UX design', 'built to convert'],
        'hero_lead': (
            'Web, SaaS, and mobile interfaces people trust in seconds and navigate effortlessly — '
            'designed from research, wireframes, and scalable design systems.'
        ),
        'hero_stats': [
            {'label': 'Experience', 'value': '15', 'suffix': '+', 'note': 'Years crafting digital products'},
            {'label': 'Handoff', 'value': 'Dev', 'suffix': '-Ready', 'note': 'Clean Figma tokens & components'},
            {'label': 'Focus', 'value': '100', 'suffix': '%', 'note': 'Usability & conversion first'},
            {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
        ],
        'showcase_title_lines': ['UI/UX design', 'services'],
        'showcase_items': [
            {
                'num': '01',
                'title': 'Website & landing page UI',
                'description': 'Editorial, high-converting web layouts designed around clear hierarchy, trust signals, and responsive breakpoints.',
                'image': 'images/portfolio/rts-website.webp',
                'alt': 'Custom website UI design by Medowa Global',
                'project_label': 'RTS Website',
                'project_cat': 'Web UI Design',
            },
            {
                'num': '02',
                'title': 'SaaS & web app interfaces',
                'description': 'Clean dashboards, onboarding flows, and complex data tables simplified for everyday clarity.',
                'image': 'images/portfolio/codelayer-erp.webp',
                'alt': 'Enterprise SaaS UI/UX design by Medowa Global',
                'project_label': 'Codelayer ERP',
                'project_cat': 'Product UI/UX',
            },
            {
                'num': '03',
                'title': 'Mobile app UI/UX',
                'description': 'Thumb-friendly iOS and Android flows, interactive prototypes, and clean component specs.',
                'image': 'images/portfolio/smartb-platform.webp',
                'alt': 'Mobile and web app interface design by Medowa Global',
                'project_label': 'SmartB Platform',
                'project_cat': 'App Design',
            },
            {
                'num': '04',
                'title': 'Design systems & component kits',
                'description': 'Reusable Figma variables, typography scales, and UI components that keep engineering fast and consistent.',
                'image': 'images/portfolio/greennest-coworking.webp',
                'alt': 'Design system and brand UI components by Medowa Global',
                'project_label': 'GreenNest UI',
                'project_cat': 'Design System',
            },
        ],
        'process_title_lines': ['How we design your', 'product, step by step'],
        'process_cta_label': 'Get a UI/UX design quote',
        'process_steps': [
            {'num': '01', 'title': 'Research & flows', 'description': 'We audit user goals, competitor UX, and key conversion journeys.'},
            {'num': '02', 'title': 'Wireframes', 'description': 'Low-friction layout architecture approved before visual polish begins.'},
            {'num': '03', 'title': 'Visual UI & prototype', 'description': 'High-fidelity responsive screens and interactive Figma prototypes.'},
            {'num': '04', 'title': 'Design system & handoff', 'description': 'Clean component tokens and direct collaboration with developers.'},
        ],
        'faq_title_lines': ['UI/UX', 'design', 'FAQs'],
        'service_faq_items': [
            {'question': 'Do you deliver interactive Figma prototypes and design systems?', 'answer': 'Yes. Every UI/UX project includes organized Figma frames, reusable components, typography/color tokens, and clickable prototypes.'},
            {'question': 'Can your team also develop the designs into live code or WordPress?', 'answer': 'Yes. Our UI/UX designers work side by side with our web and app developers so nothing gets lost in handoff.'},
            {'question': 'Do you redesign existing websites or SaaS dashboards?', 'answer': 'Yes. We frequently audit and modernize existing products to lift clarity, speed, and conversion.'},
            {'question': 'How long does a UI/UX engagement take?', 'answer': 'Website UI/UX typically takes 2 to 3 weeks; full SaaS or mobile app design takes 3 to 6 weeks depending on screen count.'},
        ],
        'included_lead': 'Everything below is included in our UI/UX design deliverables.',
        'included_items': [
            {'title': 'User flows & wireframes', 'description': 'Clear information architecture before high-fidelity visual design.'},
            {'title': 'Desktop & mobile screens', 'description': 'Responsive layouts designed intentionally for every breakpoint.'},
            {'title': 'Interactive Figma prototype', 'description': 'Clickable user journeys you can test and share with stakeholders.'},
            {'title': 'Reusable design tokens', 'description': 'Consistent spacing, color, and typography variables for clean code.'},
            {'title': 'Conversion-focused UX', 'description': 'CTAs, forms, and proof structured to drive qualified inquiries.'},
            {'title': 'Developer-ready handoff', 'description': 'Organized Figma files with assets and specs ready for build.'},
        ],
    }


class BrandingServiceView(ConfiguredServiceView):
    """Dedicated Branding service page."""

    template_name = 'website/services/detail.html'
    SERVICE_CONFIG = {
        'page_title': 'Branding & Visual Identity Systems | Medowa Global',
        'meta_description': (
            'Strategic branding, logo design, visual identity systems, and brand guidelines '
            'crafted by Medowa Global.'
        ),
        'hero_kicker': 'Brand Strategy & Visual Identity',
        'hero_title_lines': ['Branding that', 'earns trust'],
        'hero_lead': (
            'Distinctive logos, cohesive color and typography systems, and practical brand '
            'guidelines that make your business unmistakable across web, print, and social.'
        ),
        'hero_stats': [
            {'label': 'Experience', 'value': '15', 'suffix': '+', 'note': 'Years shaping brand identities'},
            {'label': 'Deliverables', 'value': 'Vector', 'note': 'Scalable print & digital assets'},
            {'label': 'Usage', 'value': '100', 'suffix': '%', 'note': 'Full brand & source ownership'},
            {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
        ],
        'showcase_title_lines': ['Branding &', 'identity services'],
        'showcase_items': [
            {
                'num': '01',
                'title': 'Logo & mark architecture',
                'description': 'Timeless primary marks, icon variants, and dark/light lockups built to stay sharp at every size.',
                'image': 'images/portfolio/smartb-platform.webp',
                'alt': 'SmartB brand identity and visual mark by Medowa Global',
                'project_label': 'SmartB Identity',
                'project_cat': 'Brand Mark',
            },
            {
                'num': '02',
                'title': 'Visual identity systems',
                'description': 'Curated color palettes, typography pairings, and graphic motifs that unify every touchpoint.',
                'image': 'images/portfolio/greennest-coworking.webp',
                'alt': 'GreenNest visual identity system by Medowa Global',
                'project_label': 'GreenNest Brand',
                'project_cat': 'Identity System',
            },
            {
                'num': '03',
                'title': 'Brand guidelines & stationery',
                'description': 'Clear brand books, business cards, pitch decks, and social templates your team can apply effortlessly.',
                'image': 'images/portfolio/rts-website.webp',
                'alt': 'Corporate brand guidelines and digital presence by Medowa Global',
                'project_label': 'RTS Rebrand',
                'project_cat': 'Brand Book',
            },
            {
                'num': '04',
                'title': 'Rebranding for digital scale',
                'description': 'Modernizing legacy company identities for digital-first credibility without losing earned recognition.',
                'image': 'images/portfolio/codelayer-erp.webp',
                'alt': 'Enterprise brand modernization by Medowa Global',
                'project_label': 'Codelayer Brand',
                'project_cat': 'Rebrand',
            },
        ],
        'process_title_lines': ['How we craft your', 'brand identity, step by step'],
        'process_cta_label': 'Get a branding quote',
        'process_steps': [
            {'num': '01', 'title': 'Brand discovery', 'description': 'We study your positioning, audience, competitors, and visual personality.'},
            {'num': '02', 'title': 'Concept directions', 'description': 'We present distinct creative directions with real-world mockups.'},
            {'num': '03', 'title': 'Refinement', 'description': 'We polish your chosen direction across typography, color, and lockups.'},
            {'num': '04', 'title': 'Brand kit handover', 'description': 'You receive complete vector files, web assets, and a practical brand guide.'},
        ],
        'faq_title_lines': ['Branding', 'services', 'FAQs'],
        'service_faq_items': [
            {'question': 'What files do we receive in a branding package?', 'answer': 'You receive vector source files (SVG, AI/EPS, PDF), web-ready PNG/WebP lockups for light and dark backgrounds, color/font specs, and brand guidelines.'},
            {'question': 'Can you refresh our existing logo without starting from zero?', 'answer': 'Yes. We frequently modernize legacy logos and build cohesive digital design systems around them.'},
            {'question': 'Do you also apply the new brand to our website and social media?', 'answer': 'Yes. Our web and creative teams roll out your new identity seamlessly across your website, campaigns, and stationery.'},
            {'question': 'How long does a branding project take?', 'answer': 'Most complete identity projects take 2 to 4 weeks from discovery to final asset kit.'},
        ],
        'included_lead': 'Everything below is included in our brand identity deliverables.',
        'included_items': [
            {'title': 'Primary & secondary lockups', 'description': 'Logo variations for light, dark, horizontal, and icon-only placements.'},
            {'title': 'Color & typography system', 'description': 'Web, print, and social color tokens plus licensed font pairings.'},
            {'title': 'Brand guidelines PDF', 'description': 'Clear rules for spacing, usage, imagery, and visual consistency.'},
            {'title': 'Social & collateral kit', 'description': 'Profile avatars, cover banners, and business card / deck templates.'},
            {'title': 'Full vector source files', 'description': 'SVG, PDF, and editable source files with 100% ownership.'},
            {'title': 'Web-ready asset pack', 'description': 'Optimized favicons, OG images, and crisp WebP brand marks.'},
        ],
    }


class UserExperienceView(ConfiguredServiceView):
    """Dedicated User Experience (UX) service page."""

    template_name = 'website/services/detail.html'
    SERVICE_CONFIG = {
        'page_title': 'User Experience (UX) Research & Optimization | Medowa Global',
        'meta_description': (
            'UX audits, user journey mapping, information architecture, and conversion '
            'optimization by Medowa Global.'
        ),
        'hero_kicker': 'UX Research & Conversion Architecture',
        'hero_title_lines': ['User experience', 'that removes friction'],
        'hero_lead': (
            'Turn confusing navigation and leaky forms into intuitive customer journeys — '
            'backed by UX audits, user flows, and measurable conversion improvements.'
        ),
        'hero_stats': [
            {'label': 'Focus', 'value': 'CRO', 'suffix': '+UX', 'note': 'Usability & conversion alignment'},
            {'label': 'Research', 'value': '100', 'suffix': '%', 'note': 'Data & heuristic driven'},
            {'label': 'Experience', 'value': '15', 'suffix': '+', 'note': 'Years optimizing web funnels'},
            {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
        ],
        'showcase_title_lines': ['User experience', 'services'],
        'showcase_items': [
            {
                'num': '01',
                'title': 'UX & conversion audits',
                'description': 'Pinpoint exactly where visitors drop off using heuristic reviews, analytics funnels, and session insights.',
                'image': 'images/portfolio/codelayer-erp.webp',
                'alt': 'UX audit and SaaS workflow optimization by Medowa Global',
                'project_label': 'Codelayer UX',
                'project_cat': 'UX Audit',
            },
            {
                'num': '02',
                'title': 'Information architecture & navigation',
                'description': 'Organize complex service catalogs and product menus so buyers find what they need in two clicks.',
                'image': 'images/portfolio/rts-website.webp',
                'alt': 'Website navigation and UX architecture by Medowa Global',
                'project_label': 'RTS Architecture',
                'project_cat': 'Information Architecture',
            },
            {
                'num': '03',
                'title': 'Checkout & lead-form optimization',
                'description': 'Streamline multi-step forms, mobile inputs, and trust cues to lift completion rates immediately.',
                'image': 'images/portfolio/greennest-coworking.webp',
                'alt': 'Conversion-focused booking and lead form UX by Medowa Global',
                'project_label': 'GreenNest Funnel',
                'project_cat': 'Conversion UX',
            },
            {
                'num': '04',
                'title': 'Accessibility & mobile usability',
                'description': 'WCAG-aligned contrast, keyboard navigation, and thumb-friendly mobile layouts for every user.',
                'image': 'images/portfolio/smartb-platform.webp',
                'alt': 'Mobile-first accessible UX design by Medowa Global',
                'project_label': 'SmartB Mobile UX',
                'project_cat': 'Mobile Usability',
            },
        ],
        'process_title_lines': ['How we improve your', 'user experience, step by step'],
        'process_cta_label': 'Get a UX audit quote',
        'process_steps': [
            {'num': '01', 'title': 'Heuristic & data audit', 'description': 'We review analytics, drop-off points, mobile usability, and page speed.'},
            {'num': '02', 'title': 'Journey & IA mapping', 'description': 'We restructure navigation, user flows, and content hierarchy.'},
            {'num': '03', 'title': 'Wireframes & prototypes', 'description': 'We design friction-free screens and test key interactions.'},
            {'num': '04', 'title': 'Implement & measure', 'description': 'We ship improvements to your site/app and track conversion lift.'},
        ],
        'faq_title_lines': ['User', 'experience', 'FAQs'],
        'service_faq_items': [
            {'question': 'Can we book a UX audit for an existing website without a full rebuild?', 'answer': 'Yes. Our UX audit delivers prioritized, actionable fixes you can apply immediately to lift conversions.'},
            {'question': 'How does UX connect with SEO and paid ads?', 'answer': 'Better UX lowers bounce rates, improves Core Web Vitals, and increases the percentage of organic and paid clicks that convert.'},
            {'question': 'Do you test mobile and accessibility usability?', 'answer': 'Yes. Every UX review covers mobile ergonomics, readability, keyboard navigation, and contrast standards.'},
            {'question': 'How long does a UX engagement take?', 'answer': 'Focused UX audits take 1 to 2 weeks; full journey redesigns take 2 to 4 weeks.'},
        ],
        'included_lead': 'Everything below is included in our User Experience deliverables.',
        'included_items': [
            {'title': 'Heuristic & funnel audit', 'description': 'Screen-by-screen review identifying friction and conversion leaks.'},
            {'title': 'User journey & IA maps', 'description': 'Clear sitemap, navigation logic, and buyer flow diagrams.'},
            {'title': 'Wireframe recommendations', 'description': 'Redesigned layouts for high-impact landing, pricing, and form pages.'},
            {'title': 'Mobile ergonomics review', 'description': 'Tap targets, scroll pacing, and responsive clarity checks.'},
            {'title': 'Accessibility checklist', 'description': 'Contrast, focus order, and semantic landmark recommendations.'},
            {'title': 'Prioritized action roadmap', 'description': 'Quick wins vs. strategic improvements ranked by expected ROI.'},
        ],
    }


class CreativeDesignView(ConfiguredServiceView):
    """Dedicated Creative Design service page."""

    template_name = 'website/services/detail.html'
    SERVICE_CONFIG = {
        'page_title': 'Creative Design & Campaign Visuals | Medowa Global',
        'meta_description': (
            'Scroll-stopping campaign creatives, social media visuals, launch posters, and '
            'performance ad designs crafted by Medowa Global.'
        ),
        'hero_kicker': 'Campaign & Brand Visuals',
        'hero_title_lines': ['Creative design', 'that stops the scroll'],
        'hero_lead': (
            'High-impact ad creatives, social campaign posters, pitch decks, and motion-ready '
            'visuals crafted to capture attention and elevate brand recall.'
        ),
        'hero_stats': [
            {'label': 'Experience', 'value': '15', 'suffix': '+', 'note': 'Years in digital creative'},
            {'label': 'Formats', 'value': 'Multi', 'suffix': '-Channel', 'note': 'Social, ads, print & decks'},
            {'label': 'Consistency', 'value': '100', 'suffix': '%', 'note': 'On-brand every campaign'},
            {'label': 'Satisfied Clients', 'value': '300', 'suffix': '+', 'note': 'Across 6+ countries'},
        ],
        'showcase_title_lines': ['Creative design', 'services'],
        'showcase_items': [
            {
                'num': '01',
                'title': 'Performance ad creatives',
                'description': 'Static, carousel, and short-form visual concepts built specifically to lift click-through rates on Meta & LinkedIn.',
                'image': 'images/portfolio/smartb-platform.webp',
                'alt': 'Campaign ad creative design by Medowa Global',
                'project_label': 'SmartB Campaign',
                'project_cat': 'Ad Creatives',
            },
            {
                'num': '02',
                'title': 'Posters & launch visuals',
                'description': 'Bold typography-led posters, event announcements, and product launch graphics built for instant impact.',
                'image': 'images/portfolio/greennest-coworking.webp',
                'alt': 'Brand launch poster and social visuals by Medowa Global',
                'project_label': 'GreenNest Launch',
                'project_cat': 'Poster Design',
            },
            {
                'num': '03',
                'title': 'Social media design systems',
                'description': 'Cohesive Instagram, LinkedIn, and YouTube visual templates that keep your feed unmistakable.',
                'image': 'images/portfolio/rts-website.webp',
                'alt': 'Social media visual system by Medowa Global',
                'project_label': 'RTS Social Kit',
                'project_cat': 'Social Design',
            },
            {
                'num': '04',
                'title': 'Pitch decks & marketing collateral',
                'description': 'Executive sales decks, brochures, and company profiles designed to win enterprise deals.',
                'image': 'images/portfolio/codelayer-erp.webp',
                'alt': 'Corporate pitch deck and collateral design by Medowa Global',
                'project_label': 'Codelayer Deck',
                'project_cat': 'Sales Collateral',
            },
        ],
        'process_title_lines': ['How we craft your', 'campaign visuals, step by step'],
        'process_cta_label': 'Get a creative design quote',
        'process_steps': [
            {'num': '01', 'title': 'Creative brief', 'description': 'We align on your campaign goal, target audience, formats, and key message.'},
            {'num': '02', 'title': 'Visual concepting', 'description': 'We explore bold hooks, layouts, and typography aligned with your brand.'},
            {'num': '03', 'title': 'Production & variants', 'description': 'We produce multi-ratio assets (Reels, Feed, LinkedIn, Display, Print).'},
            {'num': '04', 'title': 'Review & iterate', 'description': 'We deliver source/export packs and iterate based on live ad performance.'},
        ],
        'faq_title_lines': ['Creative', 'design', 'FAQs'],
        'service_faq_items': [
            {'question': 'Can we hire you for ongoing monthly ad and social creatives?', 'answer': 'Yes. Many clients pair our Creative Design retainer with Paid Ads or Social Media management for fresh weekly visuals.'},
            {'question': 'Do you deliver multi-size exports for Instagram, LinkedIn, and Google Display?', 'answer': 'Yes. Every campaign asset can be exported across 1:1, 4:5, 9:16, and 16:9 ratios.'},
            {'question': 'Do we receive editable source files?', 'answer': 'Yes. Final approved exports and organized source files are handed over cleanly.'},
            {'question': 'How fast is turnaround for campaign creatives?', 'answer': 'Initial campaign concepts typically arrive within 3 to 5 business days.'},
        ],
        'included_lead': 'Everything below is included in our Creative Design deliverables.',
        'included_items': [
            {'title': 'Scroll-stopping ad concepts', 'description': 'Visual hooks designed around buyer psychology and offer clarity.'},
            {'title': 'Multi-platform aspect ratios', 'description': 'Ready-to-run exports for Feed, Stories/Reels, LinkedIn, and Display.'},
            {'title': 'On-brand typography & color', 'description': 'Consistent visual language reinforcing your brand across every post.'},
            {'title': 'Editable templates & source', 'description': 'Clean Figma/source files your team can reuse and adapt.'},
            {'title': 'Print & deck readiness', 'description': 'High-resolution PDF/print exports for posters, flyers, and decks.'},
            {'title': 'Performance iteration', 'description': 'Creative refreshes informed by what actually drives clicks and leads.'},
        ],
    }


class CareersView(TemplateView):
    """Careers page showcasing open positions across Digital Marketing, Web & Design."""

    template_name = 'website/careers.html'

    OPEN_ROLES = [
        {
            'code': '01',
            'title': 'Senior SEO Strategist',
            'department': 'digital-marketing',
            'department_label': 'Digital Marketing',
            'type': 'Full Time',
            'experience': '2 - 5 Years Exp',
            'location': 'Trivandrum (On-site/Hybrid)',
            'description': (
                'Lead advanced organic growth strategies for enterprise clients across Kerala, '
                'Bangalore, and GCC markets. Architect content hubs, conduct technical site audits, '
                'and build sustainable rank-1 Google visibility.'
            ),
            'skills': [
                'Technical SEO',
                'Ahrefs & SEMrush',
                'Google Analytics 4',
                'Schema Markup',
                'Search Console',
            ],
        },
        {
            'code': '02',
            'title': 'Performance Marketing Specialist (Google & Meta Ads)',
            'department': 'digital-marketing',
            'department_label': 'Digital Marketing',
            'type': 'Full Time',
            'experience': '1 - 4 Years Exp',
            'location': 'Trivandrum',
            'description': (
                'Plan, launch, and optimize high-converting paid media campaigns. Manage monthly '
                'ad budgets with rigorous ROAS metrics, audience targeting, landing page testing, '
                'and conversion tracking.'
            ),
            'skills': [
                'Google Ads',
                'Meta Ads Manager',
                'ROAS Optimization',
                'GTM & CAPI',
                'A/B Testing',
            ],
        },
        {
            'code': '03',
            'title': 'Full-Stack Web Developer (PHP / Modern JS)',
            'department': 'web-technology',
            'department_label': 'Web & Technology',
            'type': 'Full Time',
            'experience': '2 - 4 Years Exp',
            'location': 'Trivandrum',
            'description': (
                'Architect blazing-fast custom web applications, high-converting interactive '
                'landing pages, and clean database integrations. Optimize Core Web Vitals, '
                'REST APIs, and backend CMS dashboards.'
            ),
            'skills': [
                'PHP 8+',
                'MySQL',
                'Modern JavaScript',
                'REST APIs',
                'Tailwind / CSS3',
                'Performance Tuning',
            ],
        },
        {
            'code': '04',
            'title': 'UI/UX & Graphic Designer',
            'department': 'design-creative',
            'department_label': 'Design & Creative',
            'type': 'Full Time',
            'experience': '1 - 3 Years Exp',
            'location': 'Trivandrum',
            'description': (
                'Craft conversion-focused website interfaces, brand identity systems, and '
                'scroll-stopping campaign creatives in Figma for clients across India and GCC.'
            ),
            'skills': [
                'Figma',
                'UI/UX Design',
                'Brand Identity',
                'Campaign Creatives',
                'Design Systems',
            ],
        },
    ]

    CULTURE_PILLARS = [
        {
            'num': '01',
            'title': '15+ years of stability',
            'description': (
                'From Techbound Innovations to Medowa Global Pvt Ltd — build your career with '
                'an established agency serving 300+ clients.'
            ),
        },
        {
            'num': '02',
            'title': 'Direct ownership',
            'description': (
                'Work directly on real client outcomes across SEO, paid media, custom code, '
                'and design with zero unnecessary bureaucracy.'
            ),
        },
        {
            'num': '03',
            'title': 'Global market exposure',
            'description': (
                'Collaborate on campaigns and platforms for ambitious businesses across '
                'Kerala, Bangalore, Oman, and 6+ countries.'
            ),
        },
        {
            'num': '04',
            'title': 'Technopark & Muscat hubs',
            'description': (
                'Grow alongside senior strategists, engineers, and designers in our '
                'Thejaswini Technopark and Muscat offices.'
            ),
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        roles = self.OPEN_ROLES
        counts = {}
        labels = {}
        for role in roles:
            slug = role['department']
            counts[slug] = counts.get(slug, 0) + 1
            labels[slug] = role['department_label']

        departments = [
            {'slug': slug, 'label': labels[slug], 'count': count}
            for slug, count in counts.items()
        ]

        context.update(
            {
                'page_title': 'Careers at Medowa Global | Trivandrum & Global Roles',
                'meta_description': (
                    'Explore open roles in Digital Marketing, SEO, Performance Ads, Full-Stack '
                    'Web Development, and UI/UX Design at Medowa Global in Technopark, Trivandrum.'
                ),
                'hero_id': 'careers-hero',
                'hero_kicker': 'Careers at Medowa Global',
                'hero_title': 'Join our team',
                'hero_count': len(roles),
                'hero_lead': (
                    'Build high-impact digital products, growth campaigns, and creative systems '
                    'with our teams in Technopark Trivandrum, Kochi, and Muscat.'
                ),
                'open_roles': roles,
                'role_departments': departments,
                'roles_total': len(roles),
                'culture_pillars': self.CULTURE_PILLARS,
            }
        )
        return context


class BlogView(TemplateView):
    """Blog & Insights archive page matching fraxbit.com/blog editorial layout."""

    template_name = 'website/blog.html'

    POSTS = [
        {
            'title': 'The Complete SEO Guide for Businesses in 2027: How to Improve Your Google Rankings',
            'category': 'seo-ai-search',
            'category_label': 'SEO Strategy',
            'date': 'Dec 18, 2026',
            'datetime': '2026-12-18',
            'read_time': '11 min',
            'image': 'images/blog/blog-seo-guide.webp',
            'alt': 'Search engine optimization growth chart illustration',
            'url': 'https://medowaglobal.com/complete-seo-guide-for-businesses-2027/',
            'author': 'Medowa Editorial Team',
        },
        {
            'title': 'B2B & SaaS Marketing: How to Get More Leads Without Wasting Your Budget',
            'category': 'b2b-paid-growth',
            'category_label': 'B2B & Paid Growth',
            'date': 'Dec 15, 2026',
            'datetime': '2026-12-15',
            'read_time': '9 min',
            'image': 'images/blog/blog-b2b-saas.webp',
            'alt': 'B2B and SaaS lead generation trajectory illustration',
            'url': 'https://medowaglobal.com/b2b-saas-marketing-how-to-get-more-leads-without-wasting-your-budget/',
            'author': 'Medowa Editorial Team',
        },
        {
            'title': 'Digital Marketing Agency for Hospitality: Why Hotels and Restaurants Need One in 2027',
            'category': 'industry-growth',
            'category_label': 'Industry Growth',
            'date': 'Dec 8, 2026',
            'datetime': '2026-12-08',
            'read_time': '8 min',
            'image': 'images/blog/blog-hospitality.webp',
            'alt': 'Hospitality digital marketing brand geometry illustration',
            'url': 'https://medowaglobal.com/digital-marketing-agency-for-hospitality/',
            'author': 'Medowa Editorial Team',
        },
        {
            'title': 'Digital Marketing Agency for Travel and Tourism: What They Actually Do for Your Business',
            'category': 'industry-growth',
            'category_label': 'Travel & Tourism',
            'date': 'Dec 3, 2026',
            'datetime': '2026-12-03',
            'read_time': '7 min',
            'image': 'images/blog/blog-travel-tourism.webp',
            'alt': 'Travel and tourism digital marketing growth trajectory illustration',
            'url': 'https://medowaglobal.com/blog/',
            'author': 'Medowa Editorial Team',
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        posts = self.POSTS
        seen = {}
        for post in posts:
            slug = post['category']
            if slug not in seen:
                seen[slug] = post['category_label']

        topics = [{'slug': slug, 'label': label} for slug, label in seen.items()]

        context.update(
            {
                'page_title': 'Blog & Insights — SEO, Paid Growth & AI | Medowa Global',
                'meta_description': (
                    'Practical guides on SEO, GEO & AI search, B2B SaaS lead generation, '
                    'and digital marketing from the Medowa Global strategy team.'
                ),
                'blog_posts': posts,
                'blog_topics': topics,
            }
        )
        return context


class ContactView(TemplateView):
    """Dedicated Contact Us page matching fraxbit.com/contact."""

    template_name = 'website/contact.html'

    ENQUIRY_STEPS = [
        {
            'num': '01',
            'title': 'We read your message',
            'description': 'Your inquiry goes straight to our strategists and engineers, not to a scripted call center.',
        },
        {
            'num': '02',
            'title': 'A short discovery call',
            'description': 'We talk through your goals, target audience, and timeline to scope the right solution.',
        },
        {
            'num': '03',
            'title': 'A clear proposal',
            'description': 'You receive the scope, deliverables, and schedule in writing so you can decide with confidence.',
        },
    ]

    OFFICE_LOCATIONS = [
        {
            'region': 'Regional Office',
            'address': 'Floor No-2, Thejaswini Building, Phase I, Technopark Trivandrum, Kerala, India',
            'phone': '+91 799 41 777 54',
            'phone_href': 'tel:+917994177754',
            'map_url': 'https://maps.google.com/?q=Thejaswini+Building+Technopark+Trivandrum+Kerala+India',
        },
        {
            'region': 'Kochi Office',
            'address': 'TC 55/1668, Suraj Building, Club Road, Giri Nagar, Kadavanthra, Ernakulam, Kerala - 682020',
            'phone': '',
            'phone_href': '',
            'map_url': 'https://maps.google.com/?q=Suraj+Building+Club+Road+Giri+Nagar+Kadavanthra+Ernakulam+Kerala+682020',
        },
        {
            'region': 'Oman',
            'address': 'Al Khaleej Tower, Ghala, Muscat, Sultanate of Oman',
            'phone': '+968 9668 3770',
            'phone_href': 'tel:+96896683770',
            'map_url': 'https://maps.google.com/?q=Al+Khaleej+Tower+Ghala+Muscat+Oman',
        },
    ]

    FAQ_ITEMS = [
        {
            'question': 'How much does a website or digital marketing project cost?',
            'answer': (
                'Pricing depends on scope — whether you need a presentation website, custom web '
                'application, SEO & GEO retainer, or paid acquisition. We agree on a clear fixed '
                'scope or monthly retainer before any work begins.'
            ),
        },
        {
            'question': 'How long does a typical project take?',
            'answer': (
                'Most WordPress and presentation websites launch in 3 to 5 weeks, custom web/mobile '
                'applications in 5 to 10 weeks, and digital marketing campaigns go live within 7 to 14 days.'
            ),
        },
        {
            'question': 'Do you work with clients outside Kerala and India?',
            'answer': (
                'Yes. Alongside our offices in Trivandrum and Kochi, we actively operate from Muscat, '
                'Oman and serve 300+ clients across 6+ countries worldwide.'
            ),
        },
        {
            'question': 'What do you need from us to get started?',
            'answer': (
                'A brief overview of your business goals, target market, and timeline using the form '
                'above. We handle the technical audit, strategy, and roadmap on our discovery call.'
            ),
        },
        {
            'question': 'Do you offer ongoing support after launch?',
            'answer': (
                'Yes. Every web, software, and AI automation build includes post-launch support, '
                'with optional ongoing maintenance, SEO, and performance marketing retainers.'
            ),
        },
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'Contact Us — Start a Project | Medowa Global',
                'meta_description': (
                    'Get in touch with Medowa Global in Technopark Trivandrum, Kochi, or Muscat '
                    'for SEO, paid marketing, AI automation, and custom web development.'
                ),
                'enquiry_steps': self.ENQUIRY_STEPS,
                'office_locations': self.OFFICE_LOCATIONS,
                'faq_items': self.FAQ_ITEMS,
            }
        )
        return context
