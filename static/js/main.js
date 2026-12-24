/* ==========================================================================
   Medowa Global — Main Application Bootstrap
   Integrates GSAP, ScrollTrigger, optional Lenis, and font-load refresh.
   ========================================================================== */

(() => {
  const prefersReduced =
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function initSmoothScroll() {
    const isTouch = window.matchMedia('(hover: none), (pointer: coarse)').matches;
    if (prefersReduced || isTouch || typeof Lenis === 'undefined') return null;

    const lenis = new Lenis({
      duration: 1.1,
      easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      smoothWheel: true,
    });

    if (typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined') {
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add((time) => {
        lenis.raf(time * 1000);
      });
      gsap.ticker.lagSmoothing(0);
    } else {
      const raf = (time) => {
        lenis.raf(time);
        window.requestAnimationFrame(raf);
      };
      window.requestAnimationFrame(raf);
    }

    return lenis;
  }

  function refreshScrollTriggers() {
    if (typeof ScrollTrigger !== 'undefined') {
      ScrollTrigger.refresh();
    }
  }

  function initScrollProgressButton(lenis) {
    const btn = document.getElementById('scroll-progress-btn');
    const valueEl = document.getElementById('scroll-progress-value');
    const fillCircle = btn ? btn.querySelector('.scroll-progress-btn__fill') : null;
    if (!btn || !valueEl || !fillCircle) return;

    const circumference = 2 * Math.PI * 21;
    fillCircle.style.strokeDasharray = `${circumference}`;

    let maxScroll = 1;
    let lastPct = -1;
    let lastVisible = false;

    const measureScrollBounds = () => {
      maxScroll = Math.max(
        1,
        document.documentElement.scrollHeight - document.documentElement.clientHeight
      );
    };

    const updateProgress = () => {
      const scrollTop = window.scrollY || document.documentElement.scrollTop || 0;
      const pct = Math.min(100, Math.max(0, Math.round((scrollTop / maxScroll) * 100)));
      const visible = scrollTop > 120;

      if (visible !== lastVisible) {
        lastVisible = visible;
        btn.dataset.visible = visible ? 'true' : 'false';
      }
      if (pct !== lastPct) {
        lastPct = pct;
        valueEl.textContent = `${pct}%`;
        fillCircle.style.strokeDashoffset = `${circumference * (1 - pct / 100)}`;
      }
    };

    measureScrollBounds();
    updateProgress();
    window.addEventListener('load', () => {
      measureScrollBounds();
      updateProgress();
    });
    window.addEventListener('scroll', updateProgress, { passive: true });
    window.addEventListener(
      'resize',
      () => {
        measureScrollBounds();
        updateProgress();
      },
      { passive: true }
    );
    if (lenis) {
      lenis.on('scroll', updateProgress);
    }

    btn.addEventListener('click', () => {
      if (lenis) {
        lenis.scrollTo(0);
      } else {
        window.scrollTo({ top: 0, behavior: prefersReduced ? 'auto' : 'smooth' });
      }
    });
  }

  document.addEventListener('DOMContentLoaded', () => {
    if (!prefersReduced && typeof gsap !== 'undefined') {
      if (typeof ScrollTrigger !== 'undefined') {
        gsap.registerPlugin(ScrollTrigger);
      }
      document.documentElement.classList.add('js-enabled');
    }

    const lenis = initSmoothScroll();
    window.MedowaMotion = { lenis, refreshScrollTriggers };
    initScrollProgressButton(lenis);

    if (window.MedowaNavigation) {
      window.MedowaNavigation.init();
    }
    if (window.MedowaAnimations) {
      window.MedowaAnimations.initRadialButtons();
      window.MedowaAnimations.initReveals();
      window.MedowaAnimations.initPointerParallax();
    }

    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(refreshScrollTriggers);
    }
  });

  window.addEventListener('load', refreshScrollTriggers);

  let lastWidth = window.innerWidth;
  let resizeTimer;
  window.addEventListener(
    'resize',
    () => {
      // Ignore mobile browser URL-bar height-only resizes so ScrollTrigger never jerks mid-scroll
      if (window.innerWidth === lastWidth) return;
      lastWidth = window.innerWidth;
      window.clearTimeout(resizeTimer);
      resizeTimer = window.setTimeout(refreshScrollTriggers, 200);
    },
    { passive: true }
  );
})();
