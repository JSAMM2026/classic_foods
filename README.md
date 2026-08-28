# Classic Foods — Restaurant Website

> **Timeless Flavors, Modern Taste** — A premium, fully responsive, single-page restaurant portfolio website built for GitHub Pages deployment with zero build steps.

---

## 📁 Folder Structure

```
classic-foods/
│
├── index.html              ← Single-page HTML5 application (all 7 sections)
│
├── css/
│   └── style.css           ← Complete responsive stylesheet (mobile-first)
│
├── js/
│   └── main.js             ← All interactivity (nav, menu tabs, lightbox, etc.)
│
├── assets/
│   ├── images/
│   │   ├── hero-bg.jpg         ← Hero background (restaurant dining room)
│   │   ├── about-img.jpg       ← About section interior photo
│   │   ├── gallery-1.jpg       ← Gallery: The Bar
│   │   ├── gallery-2.jpg       ← Gallery: Chef's Table spread
│   │   ├── gallery-3.jpg       ← Gallery: Kitchen Artistry
│   │   ├── gallery-4.jpg       ← Gallery: Outdoor Terrace
│   │   └── menu/
│   │       ├── starter-1.jpg   ← Bruschetta
│   │       ├── starter-2.jpg   ← Wild Mushroom Bisque
│   │       ├── main-1.jpg      ← Classic Ribeye
│   │       ├── main-2.jpg      ← Pan-Seared Salmon
│   │       ├── dessert-1.jpg   ← Chocolate Lava Cake
│   │       ├── dessert-2.jpg   ← Classic Tiramisu
│   │       └── beverage-1.jpg  ← House Cocktails
│   │
│   └── icons/
│       └── favicon.svg     ← Restaurant favicon
│
└── README.md               ← This file
```

---

## 🚀 Deploy to GitHub Pages

### Option A — Quick Deploy (Recommended)

1. **Create a GitHub repository** (e.g., `classic-foods` or `your-username.github.io`)
2. **Upload all files** — drag and drop the entire project folder into the repo, or use `git`:

```bash
git init
git add .
git commit -m "Initial commit — Classic Foods website"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

3. Go to your repo → **Settings → Pages**
4. Under **Source**, select `Deploy from a branch`
5. Choose `main` branch and `/ (root)` folder
6. Click **Save** — your site will be live at `https://YOUR_USERNAME.github.io/YOUR_REPO/` within 1-2 minutes.

### Option B — Custom Domain

After enabling GitHub Pages, go to **Settings → Pages → Custom domain** and add your domain (e.g., `classicfoods.com`). Add a `CNAME` file to your repo root with your domain name.

---

## 🎨 Design System

### Color Palette — "Warm Elegance"

| Token | Hex | Usage |
|---|---|---|
| `--clr-primary` | `#C8A96E` | Gold accent (CTAs, highlights, prices) |
| `--clr-dark` | `#100D06` | Page background (near-black) |
| `--clr-surface` | `#231C0F` | Cards, panels |
| `--clr-light` | `#F5EDD8` | Primary text (warm white) |
| `--clr-muted` | `#8A7560` | Secondary / body text |

### Typography

| Role | Font | Weight |
|---|---|---|
| Headings | Playfair Display (Serif) | 400, 600, 700 |
| Body / UI | Inter (Sans-serif) | 300, 400, 500, 600 |

---

## 🔧 Customisation Guide

### Replacing Placeholder Content

Search for `<!-- PLACEHOLDER:` comments throughout `index.html` to find all items that need to be updated:

| Placeholder | Location | What to replace |
|---|---|---|
| Restaurant address | Contact section, Footer | Real street address |
| Phone number | Contact section, Footer | Real phone number |
| Email | Contact section, Footer, Form | Real email address |
| Social media links | Contact section, Footer | Real social URLs |
| Google Maps embed | Contact section | Real Maps iframe `src` |

### Replacing Images

Simply overwrite the files in `assets/images/` and `assets/images/menu/` with your real photos. Keep the same filenames for zero additional changes.

**Recommended image dimensions:**
| Image | Recommended Size |
|---|---|
| `hero-bg.jpg` | 1920 × 1080px min |
| `about-img.jpg` | 800 × 1000px min |
| `gallery-*.jpg` | 1200 × 800px min |
| `menu/*.jpg` | 800 × 600px min |

### Updating Menu Items

Edit the `<article class="menu-card">` blocks inside `index.html`. Each card contains:
- `<h3 class="menu-item-name">` — dish name
- `<span class="menu-item-price">` — price
- `<p class="menu-item-desc">` — description
- `<img>` tag — dish photo (swap `src` attribute)

### Adding Google Maps

In `index.html`, find the `<!-- ACTUAL EMBED -->` comment in the Contact section. Uncomment the `<iframe>` block and replace `YOUR_EMBED_CODE_HERE` with your embed URL from:
`Google Maps → Share → Embed a map → copy the URL from the iframe src attribute`

---

## ✅ Features

- [x] Fully responsive (mobile, tablet, desktop)
- [x] Sticky navigation with scroll-spy active links
- [x] Mobile hamburger menu with animated icon
- [x] Hero with Ken Burns background zoom animation
- [x] Stats bar with animated numbers
- [x] About section with decorative image frame
- [x] Tabbed menu system (Starters / Mains / Desserts / Beverages)
- [x] Menu cards with hover zoom effects and dietary tags
- [x] Gallery with CSS Grid masonry-style layout
- [x] Gallery lightbox with keyboard & swipe support
- [x] Customer testimonial cards
- [x] Contact form with mailto fallback
- [x] Google Maps placeholder (ready for embed)
- [x] Back-to-top button
- [x] Scroll-reveal animations (IntersectionObserver)
- [x] Fully accessible: semantic HTML5, ARIA labels, keyboard navigable
- [x] SEO-ready: meta tags, Open Graph, Twitter Card
- [x] Optimised: lazy loading images, `preconnect` font hints

---

## 🌐 Browser Support

Works on all modern browsers (Chrome, Firefox, Safari, Edge). Requires ES6+ JavaScript support.

---

## 📄 License

© Classic Foods. All rights reserved. This code is provided for the use of Classic Foods restaurant only.
