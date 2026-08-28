/**
 * Classic Foods — Main JavaScript
 * ================================
 * Handles:
 *  1. Sticky navigation scroll behaviour
 *  2. Hamburger mobile menu toggle
 *  3. Active nav link highlighting
 *  4. Menu category tabs
 *  5. Intersection Observer scroll-reveal animations
 *  6. Gallery lightbox
 *  7. Contact form (presentational — opens mailto)
 *  8. Back-to-top button
 *  9. Copyright year auto-update
 */

'use strict';

/* ================================================================
   CONSTANTS & STATE
================================================================ */
const SCROLL_THRESHOLD = 60;      // px from top before header gets "scrolled" class
let currentLightboxIndex = 0;     // Tracks which gallery image is open
let galleryImages = [];           // Array of { src, alt, caption } for lightbox

/* ================================================================
   1. STICKY NAVIGATION
================================================================ */
(function initStickyNav() {
  const header = document.getElementById('site-header');
  if (!header) return;

  function onScroll() {
    if (window.scrollY > SCROLL_THRESHOLD) {
      header.classList.add('scrolled');
    } else {
      header.classList.remove('scrolled');
    }
  }

  // Run on load in case page is already scrolled
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });
})();


/* ================================================================
   2. HAMBURGER MOBILE MENU
================================================================ */
(function initMobileMenu() {
  const hamburger  = document.getElementById('hamburger-btn');
  const mobileMenu = document.getElementById('mobile-menu');
  if (!hamburger || !mobileMenu) return;

  let isOpen = false;

  function openMenu() {
    isOpen = true;
    hamburger.setAttribute('aria-expanded', 'true');
    mobileMenu.classList.add('open');
    mobileMenu.removeAttribute('aria-hidden');
    document.body.style.overflow = 'hidden';
  }

  function closeMenu() {
    isOpen = false;
    hamburger.setAttribute('aria-expanded', 'false');
    mobileMenu.classList.remove('open');
    mobileMenu.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  function toggleMenu() {
    isOpen ? closeMenu() : openMenu();
  }

  // Toggle on hamburger click
  hamburger.addEventListener('click', toggleMenu);

  // Close on mobile nav link click
  mobileMenu.querySelectorAll('.mobile-nav-link, .mobile-cta').forEach(link => {
    link.addEventListener('click', closeMenu);
  });

  // Close on Escape key
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && isOpen) closeMenu();
  });
})();


/* ================================================================
   3. ACTIVE NAV LINK HIGHLIGHTING (Scroll Spy)
================================================================ */
(function initScrollSpy() {
  const sections  = document.querySelectorAll('section[id]');
  const navLinks  = document.querySelectorAll('.nav-link');
  const navHeight = parseInt(getComputedStyle(document.documentElement).getPropertyValue('--nav-height')) || 80;

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const id = entry.target.getAttribute('id');
          navLinks.forEach(link => {
            const href = link.getAttribute('href');
            link.classList.toggle('active', href === `#${id}`);
            link.setAttribute('aria-current', href === `#${id}` ? 'page' : '');
          });
        }
      });
    },
    {
      rootMargin: `-${navHeight + 10}px 0px -60% 0px`,
      threshold: 0,
    }
  );

  sections.forEach(section => observer.observe(section));
})();


/* ================================================================
   4. MENU TABS
================================================================ */
(function initMenuTabs() {
  const tabs   = document.querySelectorAll('.menu-tab');
  const panels = document.querySelectorAll('.menu-panel');
  if (!tabs.length) return;

  function activateTab(selectedTab) {
    const target = selectedTab.dataset.tab;

    tabs.forEach(tab => {
      const isSelected = tab === selectedTab;
      tab.classList.toggle('active', isSelected);
      tab.setAttribute('aria-selected', isSelected ? 'true' : 'false');
    });

    panels.forEach(panel => {
      const isTarget = panel.id === `tab-${target}`;
      panel.classList.toggle('active', isTarget);

      if (isTarget) {
        panel.removeAttribute('hidden');
        // Re-trigger reveal animations for cards in the newly shown panel
        panel.querySelectorAll('.reveal-card').forEach((card, index) => {
          card.classList.remove('revealed');
          // Small staggered delay
          setTimeout(() => {
            card.classList.add('revealed');
          }, index * 80);
        });
      } else {
        panel.setAttribute('hidden', '');
      }
    });
  }

  tabs.forEach(tab => {
    tab.addEventListener('click', () => activateTab(tab));

    // Keyboard navigation between tabs (arrow keys)
    tab.addEventListener('keydown', (e) => {
      const tabList = [...tabs];
      const currentIndex = tabList.indexOf(tab);
      let nextIndex;

      if (e.key === 'ArrowRight') {
        nextIndex = (currentIndex + 1) % tabList.length;
      } else if (e.key === 'ArrowLeft') {
        nextIndex = (currentIndex - 1 + tabList.length) % tabList.length;
      } else if (e.key === 'Home') {
        nextIndex = 0;
      } else if (e.key === 'End') {
        nextIndex = tabList.length - 1;
      } else {
        return; // Exit handler for other keys
      }

      e.preventDefault();
      tabList[nextIndex].focus();
      activateTab(tabList[nextIndex]);
    });
  });
})();


/* ================================================================
   5. SCROLL-REVEAL ANIMATIONS (IntersectionObserver)
================================================================ */
(function initScrollReveal() {
  const revealElements = document.querySelectorAll(
    '.reveal-up, .reveal-left, .reveal-right, .reveal-card'
  );

  if (!revealElements.length) return;

  // Skip animation if user prefers reduced motion
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    revealElements.forEach(el => el.classList.add('revealed'));
    return;
  }

  const revealObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('revealed');
          revealObserver.unobserve(entry.target); // Only trigger once
        }
      });
    },
    {
      rootMargin: '-80px 0px -60px 0px',
      threshold: 0.05,
    }
  );

  revealElements.forEach(el => revealObserver.observe(el));
})();


/* ================================================================
   6. GALLERY LIGHTBOX
================================================================ */
(function initGallery() {
  const lightbox      = document.getElementById('lightbox');
  const lightboxImg   = document.getElementById('lightbox-img');
  const lightboxCaption = document.getElementById('lightbox-caption');
  const closebtn      = document.getElementById('lightbox-close');
  const prevBtn       = document.getElementById('lightbox-prev');
  const nextBtn       = document.getElementById('lightbox-next');
  const backdrop      = document.getElementById('lightbox-backdrop');

  if (!lightbox || !lightboxImg) return;

  // Collect all gallery images
  const galleryFigures = document.querySelectorAll('.gallery-item');

  galleryImages = Array.from(galleryFigures).map(figure => {
    const img     = figure.querySelector('.gallery-img');
    const caption = figure.querySelector('.gallery-caption');
    return {
      src:     img ? img.src : '',
      alt:     img ? img.alt : '',
      caption: caption ? caption.textContent.trim() : '',
    };
  });

  // --- Open lightbox ---
  function openLightbox(index) {
    currentLightboxIndex = index;
    showImage(index);
    lightbox.classList.add('open');
    lightbox.removeAttribute('aria-hidden');
    document.body.style.overflow = 'hidden';
    // Focus the close button for keyboard users
    closebtn.focus();
  }

  // --- Close lightbox ---
  function closeLightbox() {
    lightbox.classList.remove('open');
    lightbox.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    // Return focus to the gallery item that triggered the lightbox
    const trigger = galleryFigures[currentLightboxIndex]?.querySelector('.gallery-zoom-btn');
    if (trigger) trigger.focus();
  }

  // --- Show a specific image ---
  function showImage(index) {
    const data = galleryImages[index];
    if (!data) return;

    lightboxImg.style.opacity = '0';
    lightboxImg.style.transform = 'scale(0.95)';

    // Brief transition for image swap
    setTimeout(() => {
      lightboxImg.src = data.src;
      lightboxImg.alt = data.alt;
      lightboxCaption.textContent = data.caption;
      lightboxImg.style.opacity = '1';
      lightboxImg.style.transform = 'scale(1)';
    }, 150);
  }

  // --- Navigate ---
  function navigate(direction) {
    currentLightboxIndex = (currentLightboxIndex + direction + galleryImages.length) % galleryImages.length;
    showImage(currentLightboxIndex);
  }

  // Attach transitions to image
  lightboxImg.style.transition = 'opacity 0.2s ease, transform 0.2s ease';

  // Bind click events on gallery items / zoom buttons
  galleryFigures.forEach((figure, index) => {
    // Clicking the zoom button opens lightbox
    const zoomBtn = figure.querySelector('.gallery-zoom-btn');
    if (zoomBtn) {
      zoomBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        openLightbox(index);
      });
    }

    // Clicking the image itself also opens lightbox
    const img = figure.querySelector('.gallery-img');
    if (img) {
      img.addEventListener('click', () => openLightbox(index));
      img.style.cursor = 'pointer';
    }
  });

  // Close button
  closebtn.addEventListener('click', closeLightbox);

  // Backdrop click to close
  backdrop.addEventListener('click', closeLightbox);

  // Prev / Next buttons
  prevBtn.addEventListener('click', () => navigate(-1));
  nextBtn.addEventListener('click', () => navigate(1));

  // Keyboard navigation
  document.addEventListener('keydown', (e) => {
    if (!lightbox.classList.contains('open')) return;

    switch (e.key) {
      case 'Escape':
        closeLightbox();
        break;
      case 'ArrowLeft':
        navigate(-1);
        break;
      case 'ArrowRight':
        navigate(1);
        break;
    }
  });

  // Touch swipe support
  let touchStartX = 0;
  lightbox.addEventListener('touchstart', (e) => {
    touchStartX = e.changedTouches[0].clientX;
  }, { passive: true });

  lightbox.addEventListener('touchend', (e) => {
    const deltaX = e.changedTouches[0].clientX - touchStartX;
    if (Math.abs(deltaX) > 50) {
      navigate(deltaX < 0 ? 1 : -1);
    }
  }, { passive: true });
})();


/* ================================================================
   7. CONTACT FORM (Presentational — mailto fallback)
================================================================ */
(function initContactForm() {
  const form = document.getElementById('contact-form');
  if (!form) return;

  form.addEventListener('submit', (e) => {
    e.preventDefault();

    const name    = document.getElementById('contact-name')?.value.trim();
    const email   = document.getElementById('contact-email')?.value.trim();
    const date    = document.getElementById('contact-date')?.value;
    const guests  = document.getElementById('contact-guests')?.value;
    const message = document.getElementById('contact-message')?.value.trim();

    // Build a mailto link with pre-filled content
    const subject = encodeURIComponent(`Table Reservation Enquiry — Classic Foods`);
    const body = encodeURIComponent(
      `Name: ${name || '—'}\n` +
      `Email: ${email || '—'}\n` +
      `Preferred Date: ${date || '—'}\n` +
      `Number of Guests: ${guests || '—'}\n\n` +
      `Special Requests:\n${message || '—'}`
    );

    // Open email client
    window.location.href = `mailto:contact@classicfoods.com?subject=${subject}&body=${body}`;
  });
})();


/* ================================================================
   8. BACK-TO-TOP BUTTON
================================================================ */
(function initBackToTop() {
  const btn = document.getElementById('back-to-top-btn');
  if (!btn) return;

  function onScroll() {
    if (window.scrollY > 500) {
      btn.classList.add('visible');
    } else {
      btn.classList.remove('visible');
    }
  }

  window.addEventListener('scroll', onScroll, { passive: true });

  btn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
})();


/* ================================================================
   9. COPYRIGHT YEAR
================================================================ */
(function setCopyrightYear() {
  const yearEl = document.getElementById('copyright-year');
  if (yearEl) {
    yearEl.textContent = new Date().getFullYear();
  }
})();


/* ================================================================
   10. SMOOTH SCROLL POLYFILL for older browsers
================================================================ */
(function initSmoothScroll() {
  // Native smooth scroll via CSS is already set with scroll-behavior: smooth
  // This adds additional offset handling for the sticky navbar
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
      const href = this.getAttribute('href');
      if (href === '#' || !href) return;

      const target = document.querySelector(href);
      if (!target) return;

      e.preventDefault();

      const navHeight = document.getElementById('site-header')?.offsetHeight || 80;
      const targetTop = target.getBoundingClientRect().top + window.scrollY - navHeight;

      window.scrollTo({
        top: targetTop,
        behavior: 'smooth',
      });
    });
  });
})();
