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

    const updateHeader = () => {
      const scrolled = window.scrollY > 24;
      header.dataset.scrolled = scrolled ? 'true' : 'false';

      const probeY = Math.max(16, header.offsetHeight * 0.5);
      const themedSections = document.querySelectorAll('[data-header-theme]');
      let activeTheme = 'dark';

      themedSections.forEach((section) => {
        const rect = section.getBoundingClientRect();
        if (rect.top <= probeY && rect.bottom > probeY) {
          activeTheme = section.dataset.headerTheme || 'dark';
        }
      });

      header.dataset.theme = activeTheme;
    };

    updateHeader();
    window.addEventListener('scroll', updateHeader, { passive: true });
    window.addEventListener('resize', updateHeader, { passive: true });

    if (window.MedowaMotion && window.MedowaMotion.lenis) {
      window.MedowaMotion.lenis.on('scroll', updateHeader);
    }
  }

  function initDesktopDropdown() {
    const drop = document.querySelector('[data-nav-dropdown]');
    if (!drop) return;

    const trigger = drop.querySelector('[data-dropdown-trigger]');
    const panel = drop.querySelector('#services-megamenu');
    if (!trigger || !panel) return;

    let closeTimer = null;

    const setOpen = (isOpen, returnFocus = false) => {
      window.clearTimeout(closeTimer);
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

    document.addEventListener('click', (event) => {
      if (!drop.contains(event.target) && trigger.getAttribute('aria-expanded') === 'true') {
        setOpen(false);
      }
    });

    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && trigger.getAttribute('aria-expanded') === 'true') {
        event.preventDefault();
        setOpen(false, true);
      }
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

  function init() {
    const header = document.getElementById('site-header');
    initRollText();
    initBrandEntrance(header);
    initScrollState(header);
    initDesktopDropdown();
    initSiteMenuOverlay(header);
  }

  return { init };
})();
