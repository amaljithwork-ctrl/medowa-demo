/* ==========================================================================
   Medowa Global — Reusable GSAP & Pointer Interaction Primitives
   ========================================================================== */

window.MedowaAnimations = (() => {
  const prefersReducedMotion = () =>
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const isTouchDevice = () =>
    window.matchMedia('(hover: none), (pointer: coarse)').matches;

  function initRadialButtons() {
    const buttons = document.querySelectorAll('.btn-medowa');
    buttons.forEach((btn) => {
      btn.addEventListener('pointerenter', (event) => {
        const rect = btn.getBoundingClientRect();
        if (!rect.width) return;
        const xPercent = ((event.clientX - rect.left) / rect.width) * 100;
        btn.style.setProperty('--btn-origin', `${Math.max(0, Math.min(100, xPercent))}%`);
      });
    });
  }

  function initReveals() {
    if (prefersReducedMotion() || typeof gsap === 'undefined') return;
    const targets = gsap.utils.toArray('[data-reveal]');
    if (!targets.length) return;

    targets.forEach((el) => {
      const delay = parseFloat(el.dataset.revealDelay || '0');
      if (typeof ScrollTrigger !== 'undefined') {
        gsap.to(el, {
          opacity: 1,
          y: 0,
          duration: 0.95,
          delay,
          ease: 'power3.out',
          clearProps: 'willChange',
          scrollTrigger: {
            trigger: el,
            start: 'top 88%',
            once: true,
          },
        });
      } else {
        gsap.to(el, {
          opacity: 1,
          y: 0,
          duration: 0.8,
          delay,
          ease: 'power3.out',
        });
      }
    });
  }

  function initPointerParallax() {
    if (prefersReducedMotion() || isTouchDevice() || typeof gsap === 'undefined') return;
    const layers = document.querySelectorAll('[data-parallax-depth]');
    if (!layers.length) return;

    let rafId = null;
    let pointerX = 0;
    let pointerY = 0;

    const update = () => {
      rafId = null;
      layers.forEach((layer) => {
        const depth = parseFloat(layer.dataset.parallaxDepth || '12');
        gsap.to(layer, {
          x: pointerX * depth,
          y: pointerY * depth,
          duration: 0.8,
          ease: 'power2.out',
          overwrite: 'auto',
        });
      });
    };

    window.addEventListener(
      'pointermove',
      (event) => {
        pointerX = (event.clientX / window.innerWidth - 0.5) * 2;
        pointerY = (event.clientY / window.innerHeight - 0.5) * 2;
        if (!rafId) {
          rafId = window.requestAnimationFrame(update);
        }
      },
      { passive: true }
    );
  }

  return {
    prefersReducedMotion,
    isTouchDevice,
    initRadialButtons,
    initReveals,
    initPointerParallax,
  };
})();
