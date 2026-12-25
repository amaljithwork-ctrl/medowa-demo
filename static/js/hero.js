/* ==========================================================================
   Medowa Global — Phase 3 Hero Animations & Sculpted 3D Dot-Ribbon Wave
   ========================================================================== */

(() => {
  const prefersReduced = () =>
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const supportsHover = () =>
    window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  function splitWordChars(word) {
    const frag = document.createDocumentFragment();
    Array.from(word).forEach((ch) => {
      const span = document.createElement('span');
      span.className = 'hero-rotator__ch';
      span.textContent = ch === ' ' ? '\u00A0' : ch;
      frag.appendChild(span);
    });
    return frag;
  }

  function initRotator(rotatorEl) {
    if (!rotatorEl || prefersReduced() || typeof gsap === 'undefined') return;
    const rawWords = (rotatorEl.dataset.words || '')
      .split(',')
      .map((w) => w.trim())
      .filter(Boolean);
    if (rawWords.length < 2) return;

    let index = 0;
    let isVisible = true;
    let isSwapping = false;
    let timerId = null;

    const renderWord = (word) => {
      const wrapper = document.createElement('span');
      wrapper.className = 'hero-rotator__word';
      wrapper.appendChild(splitWordChars(word));
      return wrapper;
    };

    const scheduleNext = () => {
      window.clearTimeout(timerId);
      timerId = window.setTimeout(swapNext, 3000);
    };

    const swapNext = () => {
      if (isSwapping) return;
      if (!isVisible || document.hidden) {
        scheduleNext();
        return;
      }

      const existingWords = rotatorEl.querySelectorAll('.hero-rotator__word');
      if (!existingWords.length) {
        scheduleNext();
        return;
      }
      // Clean up any stray word nodes if tab was backgrounded mid-transition
      for (let i = 1; i < existingWords.length; i += 1) {
        existingWords[i].remove();
      }
      const currentWrap = existingWords[0];

      isSwapping = true;
      const nextIndex = (index + 1) % rawWords.length;
      const nextWord = rawWords[nextIndex];
      const nextWrap = renderWord(nextWord);
      nextWrap.style.position = 'absolute';
      nextWrap.style.left = '0';
      nextWrap.style.top = '0';

      const outChars = currentWrap.querySelectorAll('.hero-rotator__ch');
      const inChars = nextWrap.querySelectorAll('.hero-rotator__ch');

      const startWidth = rotatorEl.getBoundingClientRect().width;
      rotatorEl.appendChild(nextWrap);
      const targetWidth = nextWrap.getBoundingClientRect().width;
      rotatorEl.style.width = `${startWidth}px`;

      const tl = gsap.timeline({
        onComplete: () => {
          currentWrap.remove();
          nextWrap.style.position = '';
          nextWrap.style.left = '';
          nextWrap.style.top = '';
          rotatorEl.style.width = '';
          rotatorEl.setAttribute('aria-label', nextWord);
          index = nextIndex;
          isSwapping = false;
          scheduleNext();
        },
      });

      tl.to(outChars, {
        y: '-115%',
        opacity: 0,
        duration: 0.3,
        stagger: 0.015,
        ease: 'power2.in',
      })
        .to(
          rotatorEl,
          {
            width: targetWidth,
            duration: 0.35,
            ease: 'power3.inOut',
          },
          0.18
        )
        .fromTo(
          inChars,
          { y: '115%', opacity: 0 },
          {
            y: '0%',
            opacity: 1,
            duration: 0.45,
            stagger: 0.018,
            ease: 'power3.out',
          },
          0.34
        );
    };

    const observer = new IntersectionObserver(
      (entries) => {
        isVisible = entries[0].isIntersecting;
      },
      { threshold: 0.1 }
    );
    observer.observe(rotatorEl);

    scheduleNext();
    window.addEventListener('beforeunload', () => window.clearTimeout(timerId));
  }

  function initEntrance(section) {
    if (prefersReduced() || typeof gsap === 'undefined') return;

    const lines = section.querySelectorAll('[data-hero-line]');
    const items = section.querySelectorAll('[data-hero-item]');

    const tl = gsap.timeline({ defaults: { overwrite: 'auto' } });

    tl.to(
      lines,
      {
        y: '0%',
        opacity: 1,
        duration: 1.15,
        stagger: 0.14,
        ease: 'power4.out',
        clearProps: 'willChange',
      },
      0.08
    ).to(
      items,
      {
        y: 0,
        opacity: 1,
        duration: 0.9,
        stagger: 0.09,
        ease: 'power3.out',
        clearProps: 'willChange',
      },
      0.32
    );
  }

  function initMagneticButtons(section) {
    if (prefersReduced() || !supportsHover() || typeof gsap === 'undefined') return;

    section.querySelectorAll('.btn-magnetic').forEach((btn) => {
      const pullX = gsap.quickTo(btn, 'x', { duration: 0.4, ease: 'power3.out' });
      const pullY = gsap.quickTo(btn, 'y', { duration: 0.4, ease: 'power3.out' });

      btn.addEventListener('pointermove', (event) => {
        const rect = btn.getBoundingClientRect();
        const relX = (event.clientX - rect.left) / rect.width - 0.5;
        const relY = (event.clientY - rect.top) / rect.height - 0.5;
        pullX(relX * 12);
        pullY(relY * 8);
      });

      btn.addEventListener('pointerleave', () => {
        pullX(0);
        pullY(0);
      });
    });
  }

  /**
   * Isometric 3D Floating Cube Cluster (inspired by Dribbble #26275265)
   * Rendered in Medowa Global's dark navy (#091F38), brand green (#159750),
   * accent green (#42D88B), and obsidian charcoal (#12161C) with peripheral
   * placement so the centered hero headline & CTAs remain crisp and readable.
   */
  function initCubeCluster(section) {
    const canvas = document.getElementById('hero-wave-canvas');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const reduced = prefersReduced();
    let width = 0;
    let height = 0;
    let cubes = [];
    let rafId = null;
    let running = false;
    let time = 0;

    let targetMouseX = 0;
    let targetMouseY = 0;
    let mouseX = 0;
    let mouseY = 0;
    let pointerPxX = -9999;
    let pointerPxY = -9999;
    let pointerInside = false;

    const PALETTES = {
      green: {
        top: ['#42D88B', '#159750'],
        left: ['#128244', '#0A4D28'],
        right: ['#19A859', '#0D6635'],
        edge: 'rgba(130, 247, 186, 0.45)',
      },
      navy: {
        top: ['#1A457A', '#0D2A4E'],
        left: ['#091F38', '#04101F'],
        right: ['#0F2E54', '#06162B'],
        edge: 'rgba(94, 154, 224, 0.32)',
      },
      obsidian: {
        top: ['#222831', '#151920'],
        left: ['#0E1116', '#06080B'],
        right: ['#161B22', '#090C10'],
        edge: 'rgba(245, 245, 242, 0.16)',
      },
    };

    const buildCubes = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      const rect = canvas.getBoundingClientRect();
      width = rect.width;
      height = rect.height;
      canvas.width = Math.floor(width * dpr);
      canvas.height = Math.floor(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      const isMobile = window.innerWidth < 768;
      const baseSize = isMobile ? 28 : Math.min(58, Math.max(44, width * 0.038));
      const stepX = baseSize * 1.92;
      const stepY = baseSize * 1.06;

      const cols = Math.ceil(width / stepX) + 3;
      const rows = Math.ceil(height / stepY) + 1;
      const startY = isMobile ? height * 0.68 : height * 0.42;

      cubes = [];
      let idx = 0;

      for (let r = 0; r < rows; r += 1) {
        const rowOffset = (r % 2) * (stepX * 0.5);
        for (let c = -1; c < cols; c += 1) {
          const sx = c * stepX + rowOffset;
          const sy = startY + r * stepY;
          if (sy > height + baseSize) continue;

          // Deterministic hash for organic clusters, elevation & Medowa palette mix
          const hash = Math.sin(c * 12.9898 + r * 78.233) * 43758.5453;
          const frac = hash - Math.floor(hash);

          const yRatio = sy / height;
          if (isMobile) {
            // Mobile: bottom band only (zero cubes at top)
            if (frac < 0.2) continue;
          } else {
            // Desktop: zero cubes in upper half; dense at bottom, tapering cleanly upward
            const yDensity = Math.max(0, Math.min(1, (yRatio - 0.42) / 0.54));
            const skipThreshold = 0.88 - yDensity * 0.74;
            if (frac < skipThreshold) continue;

            const dxCenter = Math.abs(sx - width * 0.5) / (width * 0.5);
            if (yRatio < 0.62 && dxCenter < 0.44 && frac < 0.82) continue;
          }

          let type = 'obsidian';
          if (frac > 0.72) type = 'green';
          else if (frac > 0.44) type = 'navy';

          const elev = (frac - 0.5) * baseSize * (isMobile ? 0.35 : 0.6);
          cubes.push({
            x: sx,
            y: sy - elev,
            depth: r * 100 + sy,
            size: baseSize * (0.86 + frac * 0.24),
            palette: PALETTES[type],
            phase: idx * 0.55,
            amp: isMobile ? 3.5 + (idx % 3) * 1.5 : 5 + (idx % 4) * 2.2,
            speed: 0.85 + (idx % 3) * 0.2,
            parallax: isMobile ? 0 : 8 + (idx % 4) * 4,
            activation: 0,
          });
          idx += 1;
        }
      }

      // Painter's algorithm sort (back-to-front)
      cubes.sort((a, b) => a.depth - b.depth);
    };

    const drawIsoCube = (cx, cy, size, palette, alpha, activation) => {
      const dx = size * 0.866;
      const dy = size * 0.5;
      const h = size * 0.95;

      ctx.save();
      ctx.globalAlpha = Math.min(1, alpha + activation * 0.15);

      if (activation > 0.05) {
        ctx.shadowColor = `rgba(66, 216, 139, ${(activation * 0.55).toFixed(3)})`;
        ctx.shadowBlur = 18 * activation;
      }

      // Top face
      const topGrad = ctx.createLinearGradient(cx, cy - dy, cx, cy + dy);
      topGrad.addColorStop(0, activation > 0.35 ? '#42D88B' : palette.top[0]);
      topGrad.addColorStop(1, palette.top[1]);
      ctx.beginPath();
      ctx.moveTo(cx, cy - dy);
      ctx.lineTo(cx + dx, cy);
      ctx.lineTo(cx, cy + dy);
      ctx.lineTo(cx - dx, cy);
      ctx.closePath();
      ctx.fillStyle = topGrad;
      ctx.fill();

      ctx.shadowBlur = 0;

      // Left face
      const leftGrad = ctx.createLinearGradient(cx - dx, cy, cx, cy + dy + h);
      leftGrad.addColorStop(0, palette.left[0]);
      leftGrad.addColorStop(1, palette.left[1]);
      ctx.beginPath();
      ctx.moveTo(cx - dx, cy);
      ctx.lineTo(cx, cy + dy);
      ctx.lineTo(cx, cy + dy + h);
      ctx.lineTo(cx - dx, cy + h);
      ctx.closePath();
      ctx.fillStyle = leftGrad;
      ctx.fill();

      // Right face
      const rightGrad = ctx.createLinearGradient(cx, cy + dy, cx + dx, cy + h);
      rightGrad.addColorStop(0, palette.right[0]);
      rightGrad.addColorStop(1, palette.right[1]);
      ctx.beginPath();
      ctx.moveTo(cx, cy + dy);
      ctx.lineTo(cx + dx, cy);
      ctx.lineTo(cx + dx, cy + h);
      ctx.lineTo(cx, cy + dy + h);
      ctx.closePath();
      ctx.fillStyle = rightGrad;
      ctx.fill();

      // Crisp bevel edge highlight (lights up bright #42D88B on hover activation)
      ctx.strokeStyle =
        activation > 0.08
          ? `rgba(66, 216, 139, ${Math.min(1, 0.35 + activation * 0.65).toFixed(3)})`
          : palette.edge;
      ctx.lineWidth = 1 + activation * 0.9;
      ctx.beginPath();
      ctx.moveTo(cx - dx, cy);
      ctx.lineTo(cx, cy + dy);
      ctx.lineTo(cx + dx, cy);
      ctx.moveTo(cx, cy + dy);
      ctx.lineTo(cx, cy + dy + h);
      if (activation > 0.08) {
        ctx.moveTo(cx, cy - dy);
        ctx.lineTo(cx + dx, cy);
        ctx.moveTo(cx, cy - dy);
        ctx.lineTo(cx - dx, cy);
      }
      ctx.stroke();

      ctx.restore();
    };

    const drawFrame = (t) => {
      ctx.clearRect(0, 0, width, height);

      mouseX += (targetMouseX - mouseX) * 0.06;
      mouseY += (targetMouseY - mouseY) * 0.06;

      for (let i = 0; i < cubes.length; i += 1) {
        const c = cubes[i];
        const floatY = Math.sin(t * c.speed + c.phase) * c.amp;
        const px = mouseX * c.parallax;
        const py = mouseY * (c.parallax * 0.65);

        const drawX = c.x + px;
        const drawY = c.y + floatY + py;

        // Per-cube hover activation (direct hit + gentle neighbor falloff)
        let targetAct = 0;
        if (pointerInside && supportsHover()) {
          const dist = Math.hypot(drawX - pointerPxX, drawY + c.size * 0.35 - pointerPxY);
          const hitRadius = c.size * 2.1;
          if (dist < hitRadius) {
            targetAct = Math.pow(1 - dist / hitRadius, 1.35);
          }
        }
        c.activation += (targetAct - c.activation) * 0.14;

        const hoverLift = c.activation * -22;
        drawIsoCube(
          drawX,
          drawY + hoverLift,
          c.size * (1 + c.activation * 0.06),
          c.palette,
          0.86,
          c.activation
        );
      }
    };

    const tick = () => {
      if (!running) return;
      time += 0.018;
      drawFrame(time);
      rafId = window.requestAnimationFrame(tick);
    };

    buildCubes();

    if (reduced) {
      drawFrame(0.6);
      return;
    }

    if (supportsHover()) {
      section.addEventListener(
        'pointermove',
        (event) => {
          const rect = section.getBoundingClientRect();
          pointerPxX = event.clientX - rect.left;
          pointerPxY = event.clientY - rect.top;
          pointerInside = true;
          targetMouseX = (pointerPxX / rect.width - 0.5) * 2;
          targetMouseY = (pointerPxY / rect.height - 0.5) * 2;
        },
        { passive: true }
      );

      section.addEventListener(
        'pointerleave',
        () => {
          pointerInside = false;
          targetMouseX = 0;
          targetMouseY = 0;
        },
        { passive: true }
      );
    }

    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries[0].isIntersecting;
        if (visible && !running) {
          running = true;
          rafId = window.requestAnimationFrame(tick);
        } else if (!visible && running) {
          running = false;
          if (rafId) window.cancelAnimationFrame(rafId);
        }
      },
      { threshold: 0.05 }
    );
    observer.observe(section);

    let resizeTimer;
    window.addEventListener(
      'resize',
      () => {
        window.clearTimeout(resizeTimer);
        resizeTimer = window.setTimeout(() => {
          buildCubes();
          if (!running) drawFrame(time);
        }, 200);
      },
      { passive: true }
    );
  }

  /**
   * Sculpted 3D Dot-Ribbon Wave (kept ready for instant revert if desired)
   */
  function initWaveTerrain(section) {
    const canvas = document.getElementById('hero-wave-canvas');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const reduced = prefersReduced();
    let width = 0;
    let height = 0;
    let cols = 0;
    let depthSlices = 0;
    let floorDots = [];
    let rafId = null;
    let running = false;
    let phase = 0;

    let targetMouseX = 0;
    let targetMouseY = 0;
    let mouseX = 0;
    let mouseY = 0;
    let pointerActive = 0;
    let targetPointerActive = 0;

    const buildScene = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      const rect = section.getBoundingClientRect();
      width = rect.width;
      height = rect.height;
      canvas.width = Math.floor(width * dpr);
      canvas.height = Math.floor(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      // Tightly packed columns create the sculpted 3D ribbon ridges seen in fraxbit.com
      cols = width < 768 ? 84 : 156;
      depthSlices = width < 768 ? 16 : 24;

      // Subtle background dot-grid floor
      const fCols = width < 768 ? 36 : 72;
      const fRows = width < 768 ? 14 : 22;
      floorDots = [];
      for (let r = 0; r < fRows; r += 1) {
        const zN = r / (fRows - 1);
        for (let c = 0; c < fCols; c += 1) {
          const xN = c / (fCols - 1) - 0.5;
          const h = Math.sin(c * 17.3 + r * 43.1) * 43758.5453;
          const frac = h - Math.floor(h);
          floorDots.push({ xN, zN, isAccent: frac > 0.93 });
        }
      }
    };

    const drawFrame = (t) => {
      ctx.clearRect(0, 0, width, height);

      mouseX += (targetMouseX - mouseX) * 0.06;
      mouseY += (targetMouseY - mouseY) * 0.06;
      pointerActive += (targetPointerActive - pointerActive) * 0.05;

      const fov = width < 768 ? 360 : 540;
      const baseHorizonY = height * (width < 768 ? 0.58 : 0.62) + mouseY * 14;
      const spanX = width * (width < 768 ? 1.32 : 1.18);

      // 1. Subtle distant dot floor (very faint, keeps background pure black)
      for (let i = 0; i < floorDots.length; i += 1) {
        const fd = floorDots[i];
        const depth = 1.75 - fd.zN * 1.15;
        const scale = fov / (fov * depth);
        const sx = width * 0.5 + fd.xN * width * 1.6 * scale;
        const sy = baseHorizonY * 0.85 + fd.zN * (height * 0.52) * scale;
        if (sx < 0 || sx > width || sy < 0 || sy > height) continue;

        const alpha = (0.04 + fd.zN * 0.1) * (fd.isAccent ? 1.6 : 1);
        ctx.fillStyle = fd.isAccent
          ? `rgba(66, 216, 139, ${alpha.toFixed(3)})`
          : `rgba(245, 245, 242, ${alpha.toFixed(3)})`;
        ctx.fillRect(sx, sy, 1.2, 1.2);
      }

      // 2. Sculpted 3D Dot-Ribbon Wave
      const waveAmp = width < 768 ? 46 : 74;

      for (let c = 0; c < cols; c += 1) {
        const u = c / (cols - 1); // 0..1 across width
        const xNorm = u - 0.5;

        // Taper amplitude slightly on far edges and swell toward center-right like reference
        const envelope =
          0.35 +
          0.65 * Math.sin(u * Math.PI) +
          0.35 * Math.exp(-Math.pow((u - 0.64) / 0.18, 2));

        for (let s = 0; s < depthSlices; s += 1) {
          const v = s / (depthSlices - 1); // 0 = back edge of ribbon, 1 = front edge
          const vCentered = v - 0.5;

          const depth = 1.25 - v * 0.42;
          const scale = fov / (fov * depth);

          // Multi-harmonic travelling ridge
          const primaryWave =
            Math.sin(u * 10.5 - t * 1.15 + v * 1.9) *
            Math.cos(u * 4.2 + t * 0.55 - v * 1.2);
          const secondaryHarmonic =
            Math.sin(u * 21.0 + t * 0.85 - v * 2.4) * 0.38;

          let yOffset = (primaryWave + secondaryHarmonic) * waveAmp * envelope;

          // Twist ribbon tilt gently across width
          yOffset += vCentered * 42 * Math.cos(u * 5.0 - t * 0.5);

          // Pointer ripple interaction
          if (pointerActive > 0.01) {
            const dx = xNorm - mouseX * 0.48;
            const dz = vCentered * 0.35 - mouseY * 0.25;
            const dist = Math.sqrt(dx * dx + dz * dz);
            const ripple =
              Math.exp(-dist * 5.2) *
              Math.sin(dist * 18 - t * 3.4) *
              38 *
              pointerActive;
            yOffset += ripple;
          }

          const screenX =
            width * 0.5 + (xNorm * spanX + mouseX * 26 * v) * scale;
          const screenY =
            baseHorizonY +
            vCentered * (height * 0.16) * scale -
            yOffset * scale +
            (u - 0.3) * (height * 0.08);

          if (
            screenX < -12 ||
            screenX > width + 12 ||
            screenY < -12 ||
            screenY > height + 12
          ) {
            continue;
          }

          // Ridge crest factor drives brightness and dot size
          const crest = Math.max(0, Math.min(1, (-yOffset + waveAmp * 0.65) / (waveAmp * 1.45)));
          const frontEdgeFade = 0.35 + Math.sin(v * Math.PI) * 0.65;
          const alpha = Math.min(0.98, (0.2 + crest * 0.78) * frontEdgeFade);
          const radius = (0.85 + crest * 1.15 + v * 0.35) * (width < 768 ? 0.85 : 1);

          // Deterministic accent color placement along crests & ribbon edges
          const hash = Math.sin(c * 19.7 + s * 53.3) * 43758.5453;
          const frac = hash - Math.floor(hash);

          if (frac > 0.9 && crest > 0.35) {
            ctx.fillStyle = `rgba(66, 216, 139, ${Math.min(1, alpha * 1.15).toFixed(3)})`;
          } else if (frac > 0.82) {
            ctx.fillStyle = `rgba(21, 151, 80, ${Math.min(1, alpha * 0.95).toFixed(3)})`;
          } else {
            ctx.fillStyle = `rgba(245, 245, 242, ${alpha.toFixed(3)})`;
          }

          ctx.beginPath();
          ctx.arc(screenX, screenY, radius, 0, Math.PI * 2);
          ctx.fill();
        }
      }
    };

    const tick = () => {
      if (!running) return;
      phase += 0.015;
      drawFrame(phase);
      rafId = window.requestAnimationFrame(tick);
    };

    buildScene();

    if (reduced) {
      drawFrame(1.1);
      return;
    }

    if (supportsHover()) {
      section.addEventListener(
        'pointermove',
        (event) => {
          const rect = section.getBoundingClientRect();
          targetMouseX = ((event.clientX - rect.left) / rect.width - 0.5) * 2;
          targetMouseY = ((event.clientY - rect.top) / rect.height - 0.5) * 2;
          targetPointerActive = 1;
        },
        { passive: true }
      );

      section.addEventListener(
        'pointerleave',
        () => {
          targetMouseX = 0;
          targetMouseY = 0;
          targetPointerActive = 0;
        },
        { passive: true }
      );
    }

    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries[0].isIntersecting;
        if (visible && !running) {
          running = true;
          rafId = window.requestAnimationFrame(tick);
        } else if (!visible && running) {
          running = false;
          if (rafId) window.cancelAnimationFrame(rafId);
        }
      },
      { threshold: 0.05 }
    );
    observer.observe(section);

    let resizeTimer;
    window.addEventListener(
      'resize',
      () => {
        window.clearTimeout(resizeTimer);
        resizeTimer = window.setTimeout(() => {
          buildScene();
          if (!running) drawFrame(phase);
        }, 200);
      },
      { passive: true }
    );
  }

  document.addEventListener('DOMContentLoaded', () => {
    const heroSection =
      document.getElementById('hero-section') ||
      document.getElementById('about-hero') ||
      document.getElementById('portfolio-hero') ||
      document.getElementById('products-hero') ||
      document.getElementById('services-hero') ||
      document.getElementById('service-detail-hero') ||
      document.getElementById('careers-hero') ||
      document.getElementById('contact-hero');
    if (!heroSection) return;

    initEntrance(heroSection);
    initMagneticButtons(heroSection);

    const rotator = heroSection.querySelector('[data-hero-rotator]');
    if (rotator) {
      initRotator(rotator);
    }

    if (heroSection.querySelector('#hero-wave-canvas')) {
      initCubeCluster(heroSection);
    }
  });
})();
