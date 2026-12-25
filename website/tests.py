from pathlib import Path

from django.conf import settings
from django.test import TestCase
from django.urls import reverse


class MedowaFoundationHeaderHeroTests(TestCase):
    """Tests for Phase 1 setup, Phase 2 header navigation, and Phase 3 hero section."""

    def test_home_route_renders_semantic_html_and_seo_tags(self):
        response = self.client.get(reverse('website:home'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')
        self.assertIn('<title>Digital Marketing Agency in India - Medowa Global</title>', html)
        self.assertIn('rel="canonical"', html)
        self.assertIn('property="og:title"', html)
        self.assertIn('application/ld+json', html)
        self.assertIn('medowa-logo-light.webp', html)
        self.assertIn('medowa-logo-dark.webp', html)
        self.assertIn('medowa-15-years-light.webp', html)
        self.assertIn('medowa-15-years-dark.webp', html)
        self.assertIn('id="scroll-progress-btn"', html)
        self.assertIn('id="scroll-progress-value"', html)
        self.assertIn('tokens.css', html)
        self.assertIn('header.css', html)
        self.assertIn('hero.css', html)
        self.assertIn('navigation.js', html)
        self.assertIn('hero.js', html)
        self.assertIn('sections.js', html)
        self.assertIn('main.js', html)

    def test_header_contains_required_navigation_items_in_order(self):
        response = self.client.get(reverse('website:home'))
        html = response.content.decode('utf-8')

        header_start = html.index('<header')
        header_end = html.index('</header>') + len('</header>')
        header_html = html[header_start:header_end]

        ordered_tokens = [
            'medowa-logo-light.webp',
            'aria-label="Home"',
            'aria-label="Portfolio"',
            'Our Products',
            'Our Works',
            'aria-label="Services"',
            'Engineering &amp; Innovation',
            'aria-label="About"',
            'About Us',
            'Careers',
            'Blogs',
            'Contact Us',
        ]
        positions = [header_html.index(token) for token in ordered_tokens]
        self.assertEqual(positions, sorted(positions))

        self.assertIn('aria-label="Primary navigation"', header_html)
        self.assertIn('aria-controls="portfolio-megamenu"', header_html)
        self.assertIn('aria-controls="services-megamenu"', header_html)
        self.assertIn('aria-controls="about-megamenu"', header_html)
        self.assertIn('aria-current="page"', header_html)
        self.assertIn('id="page-transition"', html)
        self.assertIn('All services', header_html)
        self.assertIn('aria-controls="mobile-nav-drawer"', header_html)
        self.assertIn('id="mobile-nav-drawer"', html)
        self.assertIn('aria-modal="true"', html)

    def test_about_page_renders_hero_and_seo_tags(self):
        response = self.client.get(reverse('website:about'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="about-hero"', html)
        self.assertIn('15+ years.', html)
        self.assertIn('Global reach.', html)
        self.assertIn('Real growth', html)
        self.assertIn('id="how-we-work"', html)
        self.assertIn('Four principles.', html)
        self.assertIn('id="about"', html)
        self.assertIn('Our Vision', html)
        self.assertIn('Our Mission', html)
        self.assertIn('id="awards"', html)
        self.assertIn('Digital BIMA Awards', html)
        self.assertIn('bima-awards-2022.webp', html)
        self.assertIn('Clutch Top Marketing Agency', html)
        self.assertIn('clutch-top-agency.webp', html)
        self.assertIn('id="team"', html)
        self.assertIn('member-placeholder.webp', html)
        self.assertIn('data-team-prev', html)
        self.assertIn('data-team-next', html)
        self.assertIn('id="contact"', html)
        self.assertIn('name="service"', html)
        self.assertIn('data-work-wall', html)
        self.assertIn('about.css', html)
        self.assertIn('aria-current="page"', html)

    def test_portfolio_page_renders_hero_filters_and_seo_tags(self):
        response = self.client.get(reverse('website:portfolio'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="portfolio-hero"', html)
        self.assertIn('id="hero-wave-canvas"', html)
        self.assertIn('Our Products', html)
        self.assertIn('Our Works', html)
        self.assertIn('work-card__frame', html)
        self.assertIn('work-card__img', html)
        self.assertIn('Codelayer Website', html)
        self.assertIn('SmartB Digital Business Card Platform', html)
        self.assertIn('portfolio.css', html)
        self.assertIn('aria-current="page"', html)

    def test_products_and_works_pages_render_with_filters(self):
        products_resp = self.client.get(reverse('website:products'))
        self.assertEqual(products_resp.status_code, 200)
        products_html = products_resp.content.decode('utf-8')
        self.assertIn('id="products-hero"', products_html)
        self.assertIn('data-portfolio-filter', products_html)
        self.assertIn('SmartB Digital Business Card Platform', products_html)
        self.assertIn('aria-current="page"', products_html)

        works_resp = self.client.get(reverse('website:works'))
        self.assertEqual(works_resp.status_code, 200)
        works_html = works_resp.content.decode('utf-8')
        self.assertIn('id="portfolio-hero"', works_html)
        self.assertIn('data-portfolio-filter', works_html)
        self.assertIn('Poster &amp; Creative Works', works_html)
        self.assertIn('Codelayer Website', works_html)
        self.assertIn('aria-current="page"', works_html)

    def test_services_page_renders_hero_and_disciplines(self):
        response = self.client.get(reverse('website:services'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="services-hero"', html)
        self.assertIn('Design, build, grow.', html)
        self.assertIn('One partner', html)
        self.assertIn('id="services-directory"', html)
        self.assertIn('01 / Engineering &amp; Innovation', html)
        self.assertIn('Software Development', html)
        self.assertIn('GEO / AI Search Optimization', html)
        self.assertIn('Agentic AI', html)
        self.assertIn('UI/UX Design', html)
        self.assertIn('id="services-faq"', html)
        self.assertIn('data-faq-accordion', html)
        self.assertIn('Good<br>', html)
        self.assertIn('services.css', html)
        self.assertIn('aria-current="page"', html)

    def test_website_development_page_renders_hero_and_showcase(self):
        response = self.client.get(reverse('website:service_website_development'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="service-detail-hero"', html)
        self.assertIn('Custom web development', html)
        self.assertIn('data-service-showcase', html)
        self.assertIn('Presentation websites', html)
        self.assertIn('WordPress websites', html)
        self.assertIn('data-showcase-progress', html)
        self.assertIn('id="how-it-works"', html)
        self.assertIn('data-service-process', html)
        self.assertIn('id="work-showcase"', html)
        self.assertIn('id="website-dev-faq"', html)
        self.assertIn('Web<br>', html)
        self.assertIn('id="what-you-get"', html)
        self.assertIn('What you get', html)
        self.assertIn('aria-current="page"', html)

    def test_software_development_page_renders_all_sections(self):
        response = self.client.get(reverse('website:service_software_development'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="service-detail-hero"', html)
        self.assertIn('Custom software', html)
        self.assertIn('Custom CRM &amp; ERP', html)
        self.assertIn('id="how-it-works"', html)
        self.assertIn('id="work-showcase"', html)
        self.assertIn('id="website-dev-faq"', html)
        self.assertIn('id="what-you-get"', html)
        self.assertIn('aria-current="page"', html)

    def test_custom_web_applications_page_renders_all_sections(self):
        response = self.client.get(reverse('website:service_custom_web_applications'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="service-detail-hero"', html)
        self.assertIn('Custom web', html)
        self.assertIn('SaaS web applications', html)
        self.assertIn('id="how-it-works"', html)
        self.assertIn('id="work-showcase"', html)
        self.assertIn('id="website-dev-faq"', html)
        self.assertIn('id="what-you-get"', html)
        self.assertIn('aria-current="page"', html)

    def test_mobile_app_development_page_renders_all_sections(self):
        response = self.client.get(reverse('website:service_mobile_app_development'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="service-detail-hero"', html)
        self.assertIn('Mobile app', html)
        self.assertIn('Cross-platform iOS &amp; Android apps', html)
        self.assertIn('id="how-it-works"', html)
        self.assertIn('id="work-showcase"', html)
        self.assertIn('id="website-dev-faq"', html)
        self.assertIn('id="what-you-get"', html)
        self.assertIn('aria-current="page"', html)

    def test_geo_ai_search_page_renders_all_sections(self):
        response = self.client.get(reverse('website:service_geo_ai_search'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="service-detail-hero"', html)
        self.assertIn('GEO &amp; AI search', html)
        self.assertIn('id="the-problem"', html)
        self.assertIn('Most brands are invisible', html)
        self.assertIn('id="platforms"', html)
        self.assertIn('ChatGPT &amp; OpenAI Search', html)
        self.assertIn('Included Every Month', html)
        self.assertIn('id="pricing"', html)
        self.assertIn('Clear scope, all', html)
        self.assertIn('id="how-it-works"', html)
        self.assertIn('id="website-dev-faq"', html)
        self.assertIn('aria-current="page"', html)

    def test_seo_page_renders_all_sections(self):
        response = self.client.get(reverse('website:service_seo'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="service-detail-hero"', html)
        self.assertIn('SEO built for', html)
        self.assertIn('id="the-problem"', html)
        self.assertIn('Why most SEO', html)
        self.assertIn('id="platforms"', html)
        self.assertIn('Technical &amp; Core Web Vitals SEO', html)
        self.assertIn('id="pricing"', html)
        self.assertIn('id="how-it-works"', html)
        self.assertIn('id="website-dev-faq"', html)
        self.assertIn('aria-current="page"', html)

    def test_ai_digital_marketing_page_renders_all_sections(self):
        response = self.client.get(reverse('website:service_ai_digital_marketing'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="service-detail-hero"', html)
        self.assertIn('AI digital', html)
        self.assertIn('id="the-problem"', html)
        self.assertIn('Most ad budgets leak', html)
        self.assertIn('id="platforms"', html)
        self.assertIn('Google Ads &amp; Performance Max', html)
        self.assertIn('id="pricing"', html)
        self.assertIn('id="how-it-works"', html)
        self.assertIn('id="website-dev-faq"', html)
        self.assertIn('aria-current="page"', html)

    def test_digital_marketing_services_page_renders_all_sections(self):
        response = self.client.get(reverse('website:service_digital_marketing_services'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="service-detail-hero"', html)
        self.assertIn('Digital marketing', html)
        self.assertIn('id="the-problem"', html)
        self.assertIn('Why fragmented marketing', html)
        self.assertIn('id="platforms"', html)
        self.assertIn('Search Engine Marketing (Google Ads)', html)
        self.assertIn('id="pricing"', html)
        self.assertIn('id="how-it-works"', html)
        self.assertIn('id="website-dev-faq"', html)
        self.assertIn('aria-current="page"', html)

    def test_content_marketing_page_renders_all_sections(self):
        response = self.client.get(reverse('website:service_content_marketing'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="service-detail-hero"', html)
        self.assertIn('Content marketing', html)
        self.assertIn('id="the-problem"', html)
        self.assertIn('Why most business content', html)
        self.assertIn('id="platforms"', html)
        self.assertIn('SEO &amp; GEO Pillar Content', html)
        self.assertIn('id="pricing"', html)
        self.assertIn('id="how-it-works"', html)
        self.assertIn('id="website-dev-faq"', html)
        self.assertIn('aria-current="page"', html)

    def test_automation_and_design_service_pages_render_all_sections(self):
        automation_routes = [
            ('website:service_ai_automations', 'AI automations'),
            ('website:service_agentic_ai', 'Agentic AI'),
            ('website:service_n8n_workflows', 'n8n workflows'),
            ('website:service_whatsapp_automation', 'WhatsApp'),
            ('website:service_ai_chatbots', 'AI chatbots'),
        ]
        for url_name, expected_heading in automation_routes:
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                html = response.content.decode('utf-8')
                self.assertEqual(html.count('<h1 '), 1)
                self.assertIn(expected_heading, html)
                self.assertIn('id="the-problem"', html)
                self.assertIn('id="platforms"', html)
                self.assertIn('id="pricing"', html)
                self.assertIn('id="how-it-works"', html)
                self.assertIn('id="website-dev-faq"', html)
                self.assertIn('aria-current="page"', html)

        design_routes = [
            ('website:service_ui_ux_design', 'UI/UX design'),
            ('website:service_branding', 'Branding that'),
            ('website:service_user_experience', 'User experience'),
            ('website:service_creative_design', 'Creative design'),
        ]
        for url_name, expected_heading in design_routes:
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                html = response.content.decode('utf-8')
                self.assertEqual(html.count('<h1 '), 1)
                self.assertIn(expected_heading, html)
                self.assertIn('data-service-showcase', html)
                self.assertIn('id="how-it-works"', html)
                self.assertIn('id="work-showcase"', html)
                self.assertIn('id="website-dev-faq"', html)
                self.assertIn('id="what-you-get"', html)
                self.assertIn('aria-current="page"', html)

    def test_hero_renders_verified_content_and_motion_hooks(self):
        response = self.client.get(reverse('website:home'))
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="hero-section"', html)
        self.assertIn('id="hero-heading"', html)
        self.assertIn('built to scale', html)
        self.assertIn('300<span class="hero-stat__plus">+</span>', html)
        self.assertIn('6<span class="hero-stat__plus">+</span>', html)
        self.assertIn('15<span class="hero-stat__plus">+</span>', html)
        self.assertIn('Get a free quote', html)
        self.assertIn('View Portfolio', html)
        self.assertIn('id="hero-wave-canvas"', html)
        self.assertNotIn('id="hero-pointer-glow"', html)

    def test_introduction_section_renders_verified_company_story(self):
        response = self.client.get(reverse('website:home'))
        html = response.content.decode('utf-8')

        self.assertIn('id="introduction"', html)
        self.assertIn('id="intro-heading"', html)
        self.assertIn('Techbound Innovations', html)
        self.assertIn('data-scroll-illuminate', html)
        self.assertIn('data-rule-draw', html)
        self.assertIn('Low returns on marketing investments?', html)
        self.assertIn('Struggling to stand out online?', html)
        self.assertIn('Overwhelmed by digital complexity?', html)

    def test_services_section_renders_four_disciplines(self):
        response = self.client.get(reverse('website:home'))
        html = response.content.decode('utf-8')

        self.assertIn('id="services"', html)
        self.assertIn('id="services-heading"', html)
        self.assertIn('Engineering &amp; Innovation', html)
        self.assertIn('Digital Growth &amp; Strategy', html)
        self.assertIn('Intelligent Systems &amp; Automation', html)
        self.assertIn('Digital Experience &amp; Design', html)
        self.assertIn('data-services-list', html)

    def test_portfolio_section_renders_verified_case_studies(self):
        response = self.client.get(reverse('website:home'))
        html = response.content.decode('utf-8')

        self.assertIn('id="portfolio"', html)
        self.assertIn('data-header-theme="light"', html)
        self.assertIn('codelayer-erp.webp', html)
        self.assertIn('rts-website.webp', html)
        self.assertIn('smartb-platform.webp', html)
        self.assertIn('greennest-coworking.webp', html)
        self.assertIn('Codelayer Website', html)
        self.assertIn('RTS Website', html)
        self.assertIn('SmartB Digital Business Card Platform', html)
        self.assertIn('GreenNest Business Centre', html)
        self.assertIn('id="work-cursor"', html)
        self.assertIn('data-work-parallax', html)
        self.assertIn('data-work-reveal', html)

    def test_about_section_renders_verified_process_and_locations(self):
        response = self.client.get(reverse('website:home'))
        html = response.content.decode('utf-8')

        self.assertIn('id="about"', html)
        self.assertIn('id="about-heading"', html)
        self.assertIn('data-process-section', html)
        self.assertIn('Discover', html)
        self.assertIn('Strategize', html)
        self.assertIn('Execute', html)
        self.assertIn('Scale', html)
        self.assertIn('Our Vision', html)
        self.assertIn('Our Mission', html)
        self.assertIn('Technopark Phase I', html)
        self.assertIn('Al Khaleej Tower, Ghala, Muscat', html)

    def test_phase_eight_sections_render_verified_stats_testimonials_blog_contact(self):
        response = self.client.get(reverse('website:home'))
        html = response.content.decode('utf-8')

        self.assertIn('id="results"', html)
        self.assertIn('id="work-showcase"', html)
        self.assertIn('View Our Portfolio', html)
        self.assertNotIn('id="team"', html)
        self.assertIn('retina.avif', html)
        self.assertIn('300+ clients.', html)
        self.assertIn('data-work-wall', html)
        self.assertIn('data-counter-target="600"', html)
        self.assertIn('id="testimonials"', html)
        self.assertIn('Suresh Pillay', html)
        self.assertIn('Pets Kart', html)
        self.assertIn('Gauri Aarcha', html)
        self.assertIn('Abhai Sasidharan', html)
        self.assertIn('id="blog"', html)
        self.assertIn('blog-seo-guide.webp', html)
        self.assertIn('blog-b2b-saas.webp', html)
        self.assertIn('blog-hospitality.webp', html)
        self.assertIn('blog-travel-tourism.webp', html)
        self.assertIn('The Complete SEO Guide for Businesses in 2027', html)
        self.assertIn('id="contact"', html)
        self.assertIn('data-contact-form', html)

    def test_footer_renders_curtain_reveal_structure_and_verified_links(self):
        response = self.client.get(reverse('website:home'))
        html = response.content.decode('utf-8')

        self.assertIn('id="site-footer"', html)
        self.assertIn('Medowa Global Pvt Ltd', html)
        self.assertIn('Floor No-2, Thejaswini Building', html)
        self.assertIn('+91 799 41 777 54', html)
        self.assertIn('+968 9668 3770', html)
        self.assertIn('data-copy-text', html)
        self.assertIn('data-back-to-top', html)
        self.assertIn('Terms &amp; Conditions', html)
        self.assertIn('Privacy Policy', html)
        self.assertNotIn('Refund &amp; Cancellation', html)

    def test_careers_page_renders_roles_filters_and_culture(self):
        response = self.client.get(reverse('website:careers'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="careers-hero"', html)
        self.assertIn('Join our team', html)
        self.assertIn('id="open-roles"', html)
        self.assertIn('data-portfolio-filter', html)
        self.assertIn('Senior SEO Strategist', html)
        self.assertIn('Performance Marketing Specialist (Google &amp; Meta Ads)', html)
        self.assertIn('Full-Stack Web Developer (PHP / Modern JS)', html)
        self.assertIn('UI/UX &amp; Graphic Designer', html)
        self.assertIn('id="careers-culture"', html)
        self.assertIn('careers.css', html)
        self.assertIn('aria-current="page"', html)

    def test_blog_page_renders_sidebar_filters_and_articles(self):
        response = self.client.get(reverse('website:blog'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="blog-archive"', html)
        self.assertIn('Practical guides on digital marketing, SEO and AI', html)
        self.assertIn('data-portfolio-filter', html)
        self.assertIn('All topics', html)
        self.assertIn('The Complete SEO Guide for Businesses in 2027', html)
        self.assertIn('blog.css', html)
        self.assertIn('aria-current="page"', html)

    def test_contact_page_renders_hero_copy_and_form(self):
        response = self.client.get(reverse('website:contact'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')

        self.assertEqual(html.count('<h1 '), 1)
        self.assertIn('id="contact-hero"', html)
        self.assertIn('Let&rsquo;s talk', html)
        self.assertIn('Start with a', html)
        self.assertIn('id="office-locations"', html)
        self.assertIn('Floor No-2, Thejaswini Building', html)
        self.assertIn('TC 55/1668, Suraj Building', html)
        self.assertIn('Al Khaleej Tower, Ghala, Muscat', html)
        self.assertIn('View on Map', html)
        self.assertIn('data-contact-form', html)
        self.assertIn('id="services-faq"', html)
        self.assertIn('contact.css', html)

    def test_required_static_files_exist(self):
        base_dir = Path(settings.BASE_DIR)
        expected_paths = [
            base_dir / 'static' / 'css' / 'tokens.css',
            base_dir / 'static' / 'css' / 'base.css',
            base_dir / 'static' / 'css' / 'careers.css',
            base_dir / 'static' / 'css' / 'blog.css',
            base_dir / 'static' / 'css' / 'contact.css',
            base_dir / 'static' / 'css' / 'components.css',
            base_dir / 'static' / 'css' / 'header.css',
            base_dir / 'static' / 'css' / 'hero.css',
            base_dir / 'static' / 'css' / 'about.css',
            base_dir / 'static' / 'css' / 'portfolio.css',
            base_dir / 'static' / 'css' / 'services.css',
            base_dir / 'static' / 'css' / 'sections.css',
            base_dir / 'static' / 'js' / 'animations.js',
            base_dir / 'static' / 'js' / 'navigation.js',
            base_dir / 'static' / 'js' / 'hero.js',
            base_dir / 'static' / 'js' / 'sections.js',
            base_dir / 'static' / 'js' / 'main.js',
            base_dir / 'static' / 'images' / 'brand' / 'medowa-logo-light.webp',
            base_dir / 'static' / 'images' / 'brand' / 'medowa-logo-dark.webp',
            base_dir / 'static' / 'images' / 'brand' / 'medowa-15-years-light.webp',
            base_dir / 'static' / 'images' / 'brand' / 'medowa-15-years-dark.webp',
            base_dir / 'static' / 'images' / 'brand' / 'medowa-connect-logo.webp',
            base_dir / 'static' / 'images' / 'brand' / 'medowa-connect-logo.png',
            base_dir / 'static' / 'images' / 'portfolio' / 'codelayer-erp.webp',
            base_dir / 'static' / 'images' / 'portfolio' / 'rts-website.webp',
            base_dir / 'static' / 'images' / 'portfolio' / 'smartb-platform.webp',
            base_dir / 'static' / 'images' / 'portfolio' / 'greennest-coworking.webp',
            base_dir / 'static' / 'images' / 'blog' / 'blog-seo-guide.webp',
            base_dir / 'static' / 'images' / 'blog' / 'blog-b2b-saas.webp',
            base_dir / 'static' / 'images' / 'blog' / 'blog-hospitality.webp',
            base_dir / 'static' / 'images' / 'blog' / 'blog-travel-tourism.webp',
            base_dir / 'static' / 'images' / 'clients' / 'retina.avif',
            base_dir / 'static' / 'images' / 'team' / 'member-placeholder.webp',
            base_dir / 'static' / 'images' / 'awards' / 'bima-awards-2022.webp',
            base_dir / 'static' / 'images' / 'awards' / 'rar-digital-awards.webp',
            base_dir / 'static' / 'images' / 'awards' / 'upcity-best-marketing.webp',
            base_dir / 'static' / 'images' / 'awards' / 'clutch-top-agency.webp',
            base_dir / 'static' / 'images' / 'awards' / 'upcity-top-ad-agency.webp',
            base_dir / 'static' / 'images' / 'icons' / 'favicon.png',
        ]
        for path in expected_paths:
            self.assertTrue(path.is_file(), f'Missing required static file: {path}')
