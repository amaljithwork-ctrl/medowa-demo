from django.views.generic import TemplateView


class HomeView(TemplateView):
    """Phase 1 foundation view rendering the base design system shell."""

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
