/* ==========================================================================
   Medowa Global — Header & Navigation Behavior
   Handles roll-text character setup, scroll glass state, dark/light theme
   inversion, 4-column Services mega-menu, and frosted site menu overlay.
   ========================================================================== */

window.MedowaNavigation = (() => {
  const prefersReduced = () =>
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function initRollText() {
    document.querySelectorAll('[data-roll-text] .roll-text').forEach((el) => {
      if (el.dataset.rollReady === 'true') return;
      const text = el.textContent.trim();
      if (!text) return;

      el.textContent = '';
      Array.from(text).forEach((char, idx) => {
        const span = document.createElement('span');
        span.className = 'roll-text__char';
        const displayChar = char === ' ' ? '\u00A0' : char;
        span.textContent = displayChar;
        span.setAttribute('data-char', displayChar);
        span.style.setProperty('--char-index', String(idx));
        el.appendChild(span);
      });
      el.dataset.rollReady = 'true';
    });
  }

  function initScrollState(header) {
    if (!header) return;

    let sectionBounds = [];
    let probeY = 36;
    let lastScrolled = null;
    let lastTheme = null;

    const measureThemes = () => {
      probeY = Math.max(16, header.offsetHeight * 0.5);
      const scrollY = window.scrollY || 0;
      sectionBounds = Array.from(document.querySelectorAll('[data-header-theme]')).map((el) => {
        const rect = el.getBoundingClientRect();
        return {
          top: rect.top + scrollY,
          bottom: rect.bottom + scrollY,
          theme: el.dataset.headerTheme || 'dark',
        };
      });
    };

    const updateHeader = () => {
      const scrollY = window.scrollY || 0;
      const scrolled = scrollY > 24;
      if (scrolled !== lastScrolled) {
        lastScrolled = scrolled;
        header.dataset.scrolled = scrolled ? 'true' : 'false';
      }

      const probeDocY = scrollY + probeY;
      let activeTheme = 'dark';
      for (let i = 0; i < sectionBounds.length; i += 1) {
        const b = sectionBounds[i];
        if (b.top <= probeDocY && b.bottom > probeDocY) {
          activeTheme = b.theme;
        }
      }

      if (activeTheme !== lastTheme) {
        lastTheme = activeTheme;
        header.dataset.theme = activeTheme;
      }
    };

    measureThemes();
    updateHeader();
    window.addEventListener('load', () => {
      measureThemes();
      updateHeader();
    });
    window.addEventListener('scroll', updateHeader, { passive: true });
    window.addEventListener(
      'resize',
      () => {
        measureThemes();
        updateHeader();
      },
      { passive: true }
    );

    if (window.MedowaMotion && window.MedowaMotion.lenis) {
      window.MedowaMotion.lenis.on('scroll', updateHeader);
    }
  }

  function initDesktopDropdown() {
    const drops = Array.from(document.querySelectorAll('[data-nav-dropdown]'));
    if (!drops.length) return;

    const controllers = [];

    drops.forEach((drop) => {
      const trigger = drop.querySelector('[data-dropdown-trigger]');
      const panelId = trigger ? trigger.getAttribute('aria-controls') : null;
      const panel = panelId ? document.getElementById(panelId) : null;
      if (!trigger || !panel) return;

      let closeTimer = null;

      const setOpen = (isOpen, returnFocus = false) => {
        window.clearTimeout(closeTimer);
        if (isOpen) {
          controllers.forEach((ctrl) => {
            if (ctrl.drop !== drop) ctrl.setOpen(false);
          });
        }

        drop.dataset.open = isOpen ? 'true' : 'false';
        trigger.setAttribute('aria-expanded', isOpen ? 'true' : 'false');

        if (isOpen) {
          panel.hidden = false;
          window.requestAnimationFrame(() => {
            panel.dataset.visible = 'true';
          });
        } else {
          panel.dataset.visible = 'false';
          window.setTimeout(() => {
            if (drop.dataset.open !== 'true') {
              panel.hidden = true;
            }
          }, 280);
          if (returnFocus) {
            trigger.focus();
          }
        }
      };

      controllers.push({ drop, trigger, setOpen });

      drop.addEventListener('pointerenter', () => {
        if (window.innerWidth < 992) return;
        setOpen(true);
      });

      drop.addEventListener('pointerleave', () => {
        if (window.innerWidth < 992) return;
        closeTimer = window.setTimeout(() => setOpen(false), 140);
      });

      drop.addEventListener('focusin', () => {
        if (window.innerWidth < 992) return;
        setOpen(true);
      });

      drop.addEventListener('focusout', (event) => {
        if (!drop.contains(event.relatedTarget)) {
          closeTimer = window.setTimeout(() => setOpen(false), 120);
        }
      });

      panel.querySelectorAll('[data-dropdown-link]').forEach((link) => {
        link.addEventListener('click', () => setOpen(false));
      });
    });

    document.addEventListener('click', (event) => {
      controllers.forEach(({ drop, trigger, setOpen }) => {
        if (!drop.contains(event.target) && trigger.getAttribute('aria-expanded') === 'true') {
          setOpen(false);
        }
      });
    });

    document.addEventListener('keydown', (event) => {
      if (event.key !== 'Escape') return;
      controllers.forEach(({ trigger, setOpen }) => {
        if (trigger.getAttribute('aria-expanded') === 'true') {
          event.preventDefault();
          setOpen(false, true);
        }
      });
    });
  }

  function initSiteMenuOverlay(header) {
    const toggle = document.getElementById('mobile-menu-toggle');
    const drawer = document.getElementById('mobile-nav-drawer');
    if (!toggle || !drawer) return;

    const backdrop = drawer.querySelector('.site-menu__backdrop');
    const notch = drawer.querySelector('.site-menu__notch');
    const panel = drawer.querySelector('.site-menu__panel');
    const items = drawer.querySelectorAll('[data-drawer-item]');
    const form = drawer.querySelector('[data-menu-form]');

    let isOpen = false;
    let activeTimeline = null;

    const getFocusable = () => {
      const candidates = [
        toggle,
        ...drawer.querySelectorAll(
          'a[href]:not([hidden]), button:not([disabled]):not([hidden]), input:not([disabled]), [tabindex]:not([tabindex="-1"])'
        ),
      ];
      return candidates.filter((el) => el.offsetParent !== null);
    };

    const setScrollLocked = (locked) => {
      document.body.style.overflow = locked ? 'hidden' : '';
      const lenis = window.MedowaMotion && window.MedowaMotion.lenis;
      if (lenis) {
        if (locked) lenis.stop();
        else lenis.start();
      }
    };

    const openDrawer = () => {
      if (isOpen) return;
      isOpen = true;
      if (activeTimeline) activeTimeline.kill();

      drawer.hidden = false;
      drawer.setAttribute('aria-hidden', 'false');
      toggle.setAttribute('aria-expanded', 'true');
      toggle.setAttribute('aria-label', 'Close navigation menu');
      if (header) header.dataset.menuOpen = 'true';
      setScrollLocked(true);

      if (!prefersReduced() && typeof gsap !== 'undefined') {
        activeTimeline = gsap.timeline();
        activeTimeline
          .fromTo(
            backdrop,
            { opacity: 0 },
            { opacity: 1, duration: 0.3, ease: 'power2.out' }
          )
          .fromTo(
            [notch, panel],
            { opacity: 0, y: -14, scale: 0.97 },
            {
              opacity: 1,
              y: 0,
              scale: 1,
              duration: 0.42,
              ease: 'power3.out',
              clearProps: 'transform',
            },
            0
          )
          .fromTo(
            items,
            { opacity: 0, y: 16 },
            {
              opacity: 1,
              y: 0,
              duration: 0.42,
              stagger: 0.045,
              ease: 'power3.out',
              clearProps: 'transform',
            },
            0.08
          );
      }

      const firstInput = drawer.querySelector('input[name="name"]');
      const firstNav = drawer.querySelector('.site-menu__nav-link');
      const focusTarget =
        window.innerWidth >= 992 && firstInput ? firstInput : firstNav;
      if (focusTarget) {
        window.requestAnimationFrame(() => focusTarget.focus());
      }
    };

    const closeDrawer = (restoreFocus = true) => {
      if (!isOpen) return;
      isOpen = false;
      if (activeTimeline) activeTimeline.kill();

      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', 'Open navigation menu');
      drawer.setAttribute('aria-hidden', 'true');
      if (header) header.dataset.menuOpen = 'false';
      setScrollLocked(false);

      const finishHide = () => {
        if (!isOpen) {
          drawer.hidden = true;
        }
      };

      if (!prefersReduced() && typeof gsap !== 'undefined') {
        activeTimeline = gsap.timeline({ onComplete: finishHide });
        activeTimeline
          .to([notch, panel], {
            opacity: 0,
            y: -10,
            scale: 0.98,
            duration: 0.25,
            ease: 'power2.in',
          })
          .to(backdrop, { opacity: 0, duration: 0.25, ease: 'power2.in' }, 0);
      } else {
        finishHide();
      }

      if (restoreFocus) {
        toggle.focus();
      }
    };

    toggle.addEventListener('click', () => {
      if (isOpen) closeDrawer(true);
      else openDrawer();
    });

    drawer.querySelectorAll('[data-drawer-close]').forEach((el) => {
      el.addEventListener('click', () => closeDrawer(true));
    });

    drawer.querySelectorAll('[data-drawer-link]').forEach((link) => {
      link.addEventListener('click', () => closeDrawer(false));
    });

    drawer.querySelectorAll('[data-interest-chip]').forEach((chip) => {
      chip.addEventListener('click', () => {
        const pressed = chip.getAttribute('aria-pressed') === 'true';
        chip.setAttribute('aria-pressed', pressed ? 'false' : 'true');
      });
    });

    if (form) {
      form.addEventListener('submit', (event) => {
        event.preventDefault();
        closeDrawer(false);
        const contactSection = document.getElementById('contact');
        if (contactSection) {
          contactSection.scrollIntoView({ behavior: prefersReduced() ? 'auto' : 'smooth' });
        }
      });
    }

    document.addEventListener('keydown', (event) => {
      if (!isOpen) return;

      if (event.key === 'Escape') {
        event.preventDefault();
        closeDrawer(true);
        return;
      }

      if (event.key === 'Tab') {
        const focusable = getFocusable();
        if (!focusable.length) return;
        const first = focusable[0];
        const last = focusable[focusable.length - 1];

        if (event.shiftKey && document.activeElement === first) {
          event.preventDefault();
          last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
          event.preventDefault();
          first.focus();
        }
      }
    });
  }

  function initBrandEntrance(header) {
    if (!header || prefersReduced() || typeof gsap === 'undefined') return;
    const logo = header.querySelector('.site-header__logo');
    const badge = header.querySelector('.availability-chip');
    const targets = [logo, badge].filter(Boolean);
    if (!targets.length) return;

    gsap.fromTo(
      targets,
      { opacity: 0, y: -8, scale: 0.94 },
      {
        opacity: 1,
        y: 0,
        scale: 1,
        duration: 0.75,
        stagger: 0.1,
        ease: 'power3.out',
        clearProps: 'transform,opacity',
      }
    );
  }

  function initPageTransitions() {
    const overlay = document.getElementById('page-transition');
    const titleEl = document.getElementById('page-transition-title');
    if (!overlay || !titleEl) return;

    const STORAGE_KEY = 'medowa_transition_label';

    const resolveLabel = (anchor) => {
      const explicit = anchor.getAttribute('data-transition-title');
      if (explicit) return explicit.replace(/\.$/, '');
      const url = new URL(anchor.href, window.location.origin);
      if (url.pathname === '/' || url.pathname === '') return 'Home';
      if (url.pathname.includes('about')) return 'About';
      if (url.pathname.includes('careers')) return 'Careers';
      if (url.pathname.includes('blog')) return 'Blog';
      if (url.pathname.includes('contact')) return 'Contact';
      if (url.pathname.includes('services')) return 'Services';
      if (
        url.pathname.includes('portfolio') ||
        url.pathname.includes('products') ||
        url.pathname.includes('our-works')
      ) {
        return 'Portfolio';
      }
      const rawText = (anchor.textContent || '').trim().split(/\s+/)[0];
      return rawText || 'Medowa';
    };

    const revealFromTransition = () => {
      let stored = null;
      try {
        stored = sessionStorage.getItem(STORAGE_KEY);
        if (stored) sessionStorage.removeItem(STORAGE_KEY);
      } catch (e) {
        stored = null;
      }

      if (!stored || prefersReduced()) {
        overlay.dataset.active = 'false';
        overlay.style.transform = '';
        overlay.style.opacity = '';
        return;
      }

      titleEl.textContent = stored;
      overlay.dataset.active = 'true';

      if (typeof gsap !== 'undefined') {
        gsap.set(overlay, { opacity: 1, yPercent: 0 });
        gsap.fromTo(
          titleEl,
          { opacity: 0.7, y: 10 },
          { opacity: 1, y: 0, duration: 0.2, ease: 'power2.out' }
        );
        gsap.to(overlay, {
          yPercent: -100,
          duration: 0.56,
          delay: 0.16,
          ease: 'power3.inOut',
          onComplete: () => {
            overlay.dataset.active = 'false';
            gsap.set(overlay, { clearProps: 'transform,opacity' });
          },
        });
      } else {
        window.setTimeout(() => {
          overlay.dataset.active = 'false';
        }, 180);
      }
    };

    revealFromTransition();
    window.addEventListener('pageshow', (event) => {
      if (event.persisted) {
        overlay.dataset.active = 'false';
        overlay.style.transform = '';
        overlay.style.opacity = '';
      }
    });

    document.addEventListener('click', (event) => {
      if (
        event.defaultPrevented ||
        event.button !== 0 ||
        event.metaKey ||
        event.ctrlKey ||
        event.shiftKey ||
        event.altKey
      ) {
        return;
      }

      const anchor = event.target.closest('a[href]');
      if (!anchor) return;

      const hrefAttr = anchor.getAttribute('href') || '';
      if (
        !hrefAttr ||
        hrefAttr.startsWith('#') ||
        hrefAttr.startsWith('mailto:') ||
        hrefAttr.startsWith('tel:') ||
        anchor.target === '_blank' ||
        anchor.hasAttribute('download')
      ) {
        return;
      }

      let targetUrl;
      try {
        targetUrl = new URL(anchor.href, window.location.origin);
      } catch (e) {
        return;
      }

      if (targetUrl.origin !== window.location.origin) return;
      if (targetUrl.pathname === window.location.pathname) return;

      if (prefersReduced()) return;

      event.preventDefault();
      const label = resolveLabel(anchor);
      titleEl.textContent = label;
      try {
        sessionStorage.setItem(STORAGE_KEY, label);
      } catch (e) {}

      overlay.dataset.active = 'true';
      if (typeof gsap !== 'undefined') {
        gsap.fromTo(
          overlay,
          { yPercent: 100, opacity: 1 },
          {
            yPercent: 0,
            duration: 0.42,
            ease: 'power3.out',
            onComplete: () => {
              window.location.href = targetUrl.href;
            },
          }
        );
        gsap.fromTo(
          titleEl,
          { opacity: 0, y: 18 },
          { opacity: 1, y: 0, duration: 0.3, delay: 0.1, ease: 'power3.out' }
        );
      } else {
        window.location.href = targetUrl.href;
      }
    });
  }

  function init() {
    const header = document.getElementById('site-header');
    initRollText();
    initBrandEntrance(header);
    initScrollState(header);
    initDesktopDropdown();
    initSiteMenuOverlay(header);
    initPageTransitions();
  }

  return { init };
})();
