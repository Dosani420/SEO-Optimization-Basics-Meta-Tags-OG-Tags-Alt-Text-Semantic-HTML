# Task 6 — SEO Optimization Basics (Flask Web App)

This project demonstrates basic SEO optimization for a website using:
- Meta tags (title, description, keywords, viewport)
- Open Graph (OG) tags for social sharing previews
- Alt text on images
- Semantic HTML (header/nav/main/section/article/footer)
- Basic performance-friendly assets (lightweight CSS/JS, optimized SVG image)
- Advanced (optional): favicon, `robots.txt`, `sitemap.xml`

## Tech Stack
- Python + Flask
- HTML (Jinja templates)
- CSS
- JavaScript

## Project Structure
```
.
├── app.py
├── requirements.txt
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── services.html
│   ├── about.html
│   └── contact.html
└── static/
    ├── css/styles.css
    ├── js/script.js
    ├── favicon.svg
    └── images/web-design-service.svg
```

## Setup & Run (Windows)
Open a terminal in the project folder and run:

```bash
pip install -r requirements.txt
python app.py
```

Then open:
- `http://127.0.0.1:5000/`

## Pages (Routes)
- **Home**: `/`
- **Services**: `/services`
- **About**: `/about`
- **Contact**: `/contact`

## SEO Checklist Mapping (Where each requirement is implemented)

### 1) Meta Tags (Head Section)
Implemented in `templates/base.html`:
- `<title>` (dynamic per page)
- `meta name="description"` (dynamic per page)
- `meta name="keywords"`
- `meta name="viewport"`

### 2) Open Graph (OG) Tags
Implemented in `templates/base.html`:
- `og:title`
- `og:description`
- `og:image`
- `og:url`

Values are provided from `app.py` via the `render_page(...)` helper.

### 3) Image Optimization
- **Alt text**: `templates/home.html` includes an `<img ... alt="...">`
- **SEO-friendly filename**: `static/images/web-design-service.svg`
- **Lightweight asset**: SVG used for fast load

### 4) Semantic HTML
Implemented in templates:
- `templates/base.html`: `header`, `nav`, `main`, `footer`
- Page templates: `section`, `article`

### 5) Heading Structure
Each page uses:
- one `h1` per page
- `h2` for section headings
- `h3` for subsections

### 6) Performance Basics
- Minified-style CSS: `static/css/styles.css`
- Minified-style JS: `static/js/script.js`
- Optimized SVG image in `static/images/`

### 7) Advanced (Optional)
- **Favicon**: `static/favicon.svg` linked in `templates/base.html`
- **robots.txt**: served at `/robots.txt` from `app.py`
- **sitemap.xml**: served at `/sitemap.xml` from `app.py` (includes all pages)

## Deliverables (Submission Guide)

### Screenshots (required)
1. **Page screenshot** (Home page recommended)
2. **Page source screenshot** showing `<head>` meta + OG tags:
   - Open the page → right click → **View page source** (or press `Ctrl+U`)

### ZIP
Zip the full project folder (it should include `app.py`, `templates/`, `static/`, `requirements.txt`).

