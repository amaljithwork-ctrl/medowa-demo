/* ==========================================================================
   Medowa Global — Section Scroll Animations (Phase 4+)
   ========================================================================== */

(() => {
  const prefersReduced = () =>
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function splitTextNodesForScroll(element) {
    const words = [];
    const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT, null);
    const textNodes = [];

    let node;
    while ((node = walker.nextNode())) {
      if (node.nodeValue && node.nodeValue.trim().length > 0) {
        textNodes.push(node);
      }
    }

    textNodes.forEach((textNode) => {
      const parent = textNode.parentElement;
      const isAccent = parent && parent.classList.contains('text-accent-green');
      const tokens = textNode.nodeValue.split(/(\s+)/);
      const frag = document.createDocumentFragment();

      tokens.forEach((token) => {
        if (!token) return;
        if (/^\s+$/.test(token)) {
          frag.appendChild(document.createTextNode(token));
        } else {
          const span = document.createElement('span');
          span.className = 'scroll-word';
          span.textContent = token;
          span.dataset.accent = isAccent ? 'true' : 'false';
          frag.appendChild(span);
          words.push(span);
        }
      });

      textNode.parentNode.replaceChild(frag, textNode);
    });

    return words;
  }

  function initScrollIllumination() {
    if (prefersReduced() || typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') {
      return;
    }

    document.querySelectorAll('[data-scroll-illuminate]').forEach((heading) => {
      const words = splitTextNodesForScroll(heading);
      if (!words.length) return;

      gsap.set(words, { opacity: 0.24 });

      gsap.to(words, {
        opacity: 1,
        stagger: 0.04,
        ease: 'none',
        scrollTrigger: {
          trigger: heading,
          start: 'top 82%',
          end: 'bottom 48%',
          scrub: 0.45,
        },
      });
    });
  }

  function initRuleDraws() {
    if (prefersReduced() || typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') {
      return;
    }

    document.querySelectorAll('[data-rule-draw]').forEach((rule) => {
      gsap.to(rule, {
        scaleX: 1,
        duration: 1.15,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: rule,
          start: 'top 88%',
          once: true,
        },
      });
    });
  }

  function initSheetOverlaps() {
    if (
      prefersReduced() ||
      typeof gsap === 'undefined' ||
      typeof ScrollTrigger === 'undefined' ||
      window.innerWidth < 992 ||
      window.matchMedia('(hover: none), (pointer: coarse)').matches
    ) {
      return;
    }

    document.querySelectorAll('[data-sheet-overlap]').forEach((sheet) => {
      const targetSelector = sheet.dataset.sheetOverlap;
      const prevSection = targetSelector ? document.querySelector(targetSelector) : null;
      if (!prevSection) return;

      // Pin the previous section in place while the next section scrolls up over it (desktop only)
      ScrollTrigger.create({
        trigger: prevSection,
        start: 'bottom bottom',
        endTrigger: sheet,
        end: 'top top',
        pin: true,
        pinSpacing: false,
        anticipatePin: 1,
        invalidateOnRefresh: true,
      });
    });
  }

  function initDisciplines() {
    const rows = document.querySelectorAll('[data-discipline]');
    if (!rows.length) return;

    if (!prefersReduced() && typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined') {
      gsap.from(rows, {
        y: 28,
        opacity: 0,
        duration: 0.85,
        stagger: 0.1,
        ease: 'power3.out',
        clearProps: 'transform,opacity',
        scrollTrigger: {
          trigger: '[data-services-list]',
          start: 'top 84%',
          once: true,
        },
      });
    }
  }

  function initPortfolioShowcase() {
    if (prefersReduced() || typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') {
      return;
    }

    document.querySelectorAll('[data-work-reveal]').forEach((frame) => {
      gsap.fromTo(
        frame,
        { clipPath: 'inset(10% 0% 0% 0% round 1.25rem)', opacity: 0.75 },
        {
          clipPath: 'inset(0% 0% 0% 0% round 1.25rem)',
          opacity: 1,
          duration: 1.05,
          ease: 'power3.out',
          clearProps: 'clipPath',
          scrollTrigger: {
            trigger: frame,
            start: 'top 86%',
            once: true,
          },
        }
      );
    });

    // Scroll-linked inner image parallax + subtle scale inside each frame
    document.querySelectorAll('[data-work-parallax]').forEach((media) => {
      gsap.fromTo(
        media,
        { yPercent: -6, scale: 1.08 },
        {
          yPercent: 6,
          scale: 1,
          ease: 'none',
          scrollTrigger: {
            trigger: media.closest('.work-card__frame'),
            start: 'top bottom',
            end: 'bottom top',
            scrub: true,
          },
        }
      );
    });

    if (window.innerWidth >= 768) {
      document.querySelectorAll('[data-work-offset]').forEach((card) => {
        gsap.to(card, {
          y: -36,
          ease: 'none',
          scrollTrigger: {
            trigger: card,
            start: 'top bottom',
            end: 'bottom top',
            scrub: true,
          },
        });
      });
    }

    // Custom VIEW Cursor on .work-card__frame (hover-capable desktop only)
    const cursor = document.getElementById('work-cursor');
    const supportsHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    if (cursor && supportsHover) {
      const setX = gsap.quickTo(cursor, 'x', { duration: 0.28, ease: 'power3.out' });
      const setY = gsap.quickTo(cursor, 'y', { duration: 0.28, ease: 'power3.out' });

      document.querySelectorAll('.work-card__frame').forEach((frame) => {
        frame.addEventListener('pointerenter', (event) => {
          setX(event.clientX);
          setY(event.clientY);
          gsap.to(cursor, { opacity: 1, scale: 1, duration: 0.26, ease: 'back.out(1.6)' });
        });

        frame.addEventListener(
          'pointermove',
          (event) => {
            setX(event.clientX);
            setY(event.clientY);
          },
          { passive: true }
        );

        frame.addEventListener('pointerleave', () => {
          gsap.to(cursor, { opacity: 0, scale: 0.4, duration: 0.2, ease: 'power2.in' });
        });
      });
    }
  }

  function initAboutProcess() {
    if (prefersReduced() || typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') {
      return;
    }

    const buildWall = document.querySelector('[data-build-wall]');
    if (buildWall) {
      const items = buildWall.querySelectorAll('.build-wall__item');
      if (items.length) {
        gsap.set(items, { opacity: 0.25 });
        gsap.to(items, {
          opacity: 1,
          stagger: 0.12,
          ease: 'none',
          scrollTrigger: {
            trigger: buildWall,
            start: 'top 84%',
            end: 'bottom 52%',
            scrub: 0.4,
          },
        });
      }
    }

    const processSection = document.querySelector('[data-process-section]');
    if (!processSection) return;

    const fill = processSection.querySelector('[data-process-fill]');
    const runner = processSection.querySelector('[data-process-runner]');
    const steps = processSection.querySelectorAll('[data-process-step]');

    if (fill && runner) {
      const tl = gsap.timeline({
        scrollTrigger: {
          trigger: processSection,
          start: 'top 76%',
          end: 'bottom 58%',
          scrub: 0.4,
        },
      });

      tl.to(fill, { scaleX: 1, ease: 'none' }, 0).to(runner, { left: '100%', ease: 'none' }, 0);
    }

    if (steps.length) {
      gsap.from(steps, {
        y: 26,
        opacity: 0,
        duration: 0.8,
        stagger: 0.1,
        ease: 'power3.out',
        clearProps: 'transform,opacity',
        scrollTrigger: {
          trigger: processSection,
          start: 'top 80%',
          once: true,
        },
      });
    }
  }

  function initCounters() {
    const statsGrid = document.querySelector('[data-stats-grid]');
    if (!statsGrid || prefersReduced() || typeof gsap === 'undefined') {
      return;
    }

    const counters = Array.from(statsGrid.querySelectorAll('[data-counter-target]'));
    if (!counters.length) return;

    let hasAnimated = false;
    const observer = new IntersectionObserver(
      (entries) => {
        if (hasAnimated || !entries[0].isIntersecting) return;
        hasAnimated = true;
        observer.disconnect();

        counters.forEach((el, idx) => {
          const target = parseInt(el.dataset.counterTarget || '0', 10);
          if (!target) return;
          const obj = { val: 0 };
          el.textContent = '0';

          gsap.to(obj, {
            val: target,
            duration: 1.4,
            delay: idx * 0.08,
            ease: 'power2.out',
            onUpdate: () => {
              el.textContent = String(Math.round(obj.val));
            },
          });
        });
      },
      { threshold: 0.35 }
    );

    observer.observe(statsGrid);
  }

  function initTestimonials() {
    const carousel = document.querySelector('[data-testimonial-carousel]');
    if (!carousel) return;

    const slides = Array.from(carousel.querySelectorAll('[data-testimonial-slide]'));
    const prevBtn = carousel.querySelector('[data-testimonial-prev]');
    const nextBtn = carousel.querySelector('[data-testimonial-next]');
    const counter = carousel.querySelector('[data-testimonial-counter]');
    const progress = carousel.querySelector('[data-testimonial-progress]');
    if (!slides.length) return;

    let current = 0;
    const total = slides.length;
    const durationSec = 6;
    let progressTween = null;
    let isVisible = false;
    let isHovered = false;

    const startProgress = () => {
      if (progressTween) {
        progressTween.kill();
        progressTween = null;
      }
      if (!progress || prefersReduced() || typeof gsap === 'undefined') {
        if (progress) progress.style.transform = 'scaleX(1)';
        return;
      }

      progressTween = gsap.fromTo(
        progress,
        { scaleX: 0 },
        {
          scaleX: 1,
          duration: durationSec,
          ease: 'none',
          paused: !isVisible || isHovered,
          onComplete: () => {
            showSlide(current + 1);
          },
        }
      );
    };

    const showSlide = (nextIdx) => {
      const idx = (nextIdx + total) % total;
      slides.forEach((slide, i) => {
        const active = i === idx;
        slide.hidden = !active;
        slide.classList.toggle('is-active', active);
      });

      if (!prefersReduced() && typeof gsap !== 'undefined') {
        gsap.fromTo(
          slides[idx],
          { opacity: 0, y: 14 },
          { opacity: 1, y: 0, duration: 0.45, ease: 'power3.out', clearProps: 'transform,opacity' }
        );
      }

      if (counter) {
        counter.textContent = `${String(idx + 1).padStart(2, '0')} / ${String(total).padStart(2, '0')}`;
      }
      current = idx;
      startProgress();
    };

    if (prevBtn) prevBtn.addEventListener('click', () => showSlide(current - 1));
    if (nextBtn) nextBtn.addEventListener('click', () => showSlide(current + 1));

    carousel.addEventListener('pointerenter', () => {
      isHovered = true;
      if (progressTween) progressTween.pause();
    });

    carousel.addEventListener('pointerleave', () => {
      isHovered = false;
      if (progressTween && isVisible) progressTween.play();
    });

    const observer = new IntersectionObserver(
      (entries) => {
        isVisible = entries[0].isIntersecting;
        if (progressTween) {
          if (isVisible && !isHovered) progressTween.play();
          else progressTween.pause();
        }
      },
      { threshold: 0.25 }
    );
    observer.observe(carousel);

    startProgress();
  }

  function initContactForm() {
    const form = document.querySelector('[data-contact-form]');
    if (!form) return;

    const statusEl = form.querySelector('[data-contact-status]');
    form.querySelectorAll('[data-interest-chip]').forEach((chip) => {
      chip.addEventListener('click', () => {
        const pressed = chip.getAttribute('aria-pressed') === 'true';
        chip.setAttribute('aria-pressed', pressed ? 'false' : 'true');
      });
    });

    form.addEventListener('submit', (event) => {
      event.preventDefault();
      const nameInput = form.querySelector('input[name="name"]');
      const emailInput = form.querySelector('input[name="email"]');
      const nameVal = nameInput ? nameInput.value.trim() : '';
      const emailVal = emailInput ? emailInput.value.trim() : '';

      if (!nameVal || !emailVal) {
        if (statusEl) {
          statusEl.textContent = 'Please enter your name and email address.';
          statusEl.style.color = '#b91c1c';
        }
        return;
      }

      if (statusEl) {
        statusEl.textContent = 'Thank you — our team will reach out shortly.';
        statusEl.style.color = 'var(--color-brand-green)';
      }
      form.reset();
      form.querySelectorAll('[data-interest-chip]').forEach((chip) => {
        chip.setAttribute('aria-pressed', 'false');
      });
    });
  }

  function initTeamSlider() {
    const slider = document.querySelector('[data-team-slider]');
    const track = document.querySelector('[data-team-track]');
    const group = document.querySelector('[data-team-group]');
    if (!slider || !track || !group) return;

    // Clone group once for seamless infinite wrap
    const clone = group.cloneNode(true);
    clone.setAttribute('aria-hidden', 'true');
    track.appendChild(clone);

    const prevBtn = document.querySelector('[data-team-prev]');
    const nextBtn = document.querySelector('[data-team-next]');
    const reduced = prefersReduced();

    let groupWidth = 0;
    let offset = 0;
    let nudgeVelocity = 0;
    let isHovered = false;
    let isVisible = false;
    let rafId = null;

    const measure = () => {
      groupWidth = group.getBoundingClientRect().width;
    };

    const wrapOffset = () => {
      if (!groupWidth) return;
      while (offset <= -groupWidth) offset += groupWidth;
      while (offset > 0) offset -= groupWidth;
    };

    const tick = () => {
      if (!isVisible) {
        rafId = null;
        return;
      }

      if (!reduced && !isHovered) {
        offset -= 0.75;
      }

      if (Math.abs(nudgeVelocity) > 0.1) {
        offset += nudgeVelocity;
        nudgeVelocity *= 0.86;
      } else {
        nudgeVelocity = 0;
      }

      wrapOffset();
      track.style.transform = `translate3d(${offset}px, 0, 0)`;
      rafId = window.requestAnimationFrame(tick);
    };

    measure();
    window.addEventListener('load', measure);
    window.addEventListener('resize', measure, { passive: true });

    slider.addEventListener('pointerenter', () => {
      isHovered = true;
    });

    slider.addEventListener('pointerleave', () => {
      isHovered = false;
    });

    slider.addEventListener('focusin', () => {
      isHovered = true;
    });

    slider.addEventListener('focusout', () => {
      isHovered = false;
    });

    const stepCard = (dir) => {
      const firstCard = group.querySelector('.team-card');
      const step = firstCard ? firstCard.getBoundingClientRect().width + 20 : 280;
      if (reduced) {
        offset += dir * step;
        wrapOffset();
        track.style.transform = `translate3d(${offset}px, 0, 0)`;
      } else {
        nudgeVelocity += dir * (step * 0.14);
      }
    };

    if (prevBtn) prevBtn.addEventListener('click', () => stepCard(1));
    if (nextBtn) nextBtn.addEventListener('click', () => stepCard(-1));

    const observer = new IntersectionObserver(
      (entries) => {
        isVisible = entries[0].isIntersecting;
        if (isVisible && !rafId) {
          rafId = window.requestAnimationFrame(tick);
        }
      },
      { threshold: 0.05 }
    );
    observer.observe(slider);
  }

  function initFooterActions() {
    document.querySelectorAll('[data-copy-text]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const text = btn.dataset.copyText || '';
        if (!text || !navigator.clipboard) return;
        navigator.clipboard.writeText(text).then(() => {
          const prev = btn.textContent;
          btn.textContent = 'Copied';
          window.setTimeout(() => {
            btn.textContent = prev;
          }, 1800);
        });
      });
    });

    const topBtn = document.querySelector('[data-back-to-top]');
    if (topBtn) {
      topBtn.addEventListener('click', () => {
        const lenis = window.MedowaMotion && window.MedowaMotion.lenis;
        if (lenis) {
          lenis.scrollTo(0);
        } else {
          window.scrollTo({ top: 0, behavior: prefersReduced() ? 'auto' : 'smooth' });
        }
      });
    }
  }

  function initPortfolioFilter() {
    const filterBar = document.querySelector('[data-portfolio-filter]');
    const grid = document.querySelector('[data-portfolio-grid]');
    if (!filterBar || !grid) return;

    const buttons = Array.from(filterBar.querySelectorAll('[data-filter-value]'));
    const cards = Array.from(grid.querySelectorAll('[data-category]'));
    if (!buttons.length || !cards.length) return;

    buttons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const value = btn.dataset.filterValue || 'all';

        buttons.forEach((b) => {
          const active = b === btn;
          b.classList.toggle('is-active', active);
          b.setAttribute('aria-selected', active ? 'true' : 'false');
        });

        const visibleCards = [];
        cards.forEach((card) => {
          const matches = value === 'all' || card.dataset.category === value;
          card.classList.toggle('is-hidden', !matches);
          if (matches) visibleCards.push(card);
        });

        if (!prefersReduced() && typeof gsap !== 'undefined' && visibleCards.length) {
          gsap.fromTo(
            visibleCards,
            { opacity: 0, y: 18 },
            { opacity: 1, y: 0, duration: 0.45, stagger: 0.06, ease: 'power3.out', clearProps: 'transform,opacity' }
          );
        }

        if (typeof ScrollTrigger !== 'undefined') {
          ScrollTrigger.refresh();
        }
      });
    });
  }

  document.addEventListener('DOMContentLoaded', () => {
    initScrollIllumination();
    initRuleDraws();
    initSheetOverlaps();
    initDisciplines();
    initPortfolioShowcase();
    initPortfolioFilter();
    initAboutProcess();
    initCounters();
    initTestimonials();
    initTeamSlider();
    initContactForm();
    initFooterActions();

    if (typeof ScrollTrigger !== 'undefined') {
      ScrollTrigger.sort();
      ScrollTrigger.refresh();
    }
  });
})();
