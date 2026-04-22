# Task 6 – SEO Optimization Basics (Flask Web App)

This project is a simple **Flask web application** demonstrating **basic SEO best practices**:

- Meta tags (title, description, keywords, viewport)
- Open Graph (OG) tags for social sharing
- Image alt text
- Semantic HTML structure
- Proper heading hierarchy
- Performance basics (lightweight CSS/JS + optimized image asset)
- Advanced (optional): favicon, `robots.txt`, `sitemap.xml`

---

## Requirements

- Python 3.9+ (recommended)

---

## Install & Run

1) Open a terminal in this project folder.

2) Install dependencies:

```bash
pip install -r requirements.txt
```

3) Run the app:

```bash
python app.py
```

4) Open the website in your browser:

- `http://127.0.0.1:5000/`

Other pages:
- `http://127.0.0.1:5000/services`
- `http://127.0.0.1:5000/about`
- `http://127.0.0.1:5000/contact`

SEO files:
- `http://127.0.0.1:5000/robots.txt`
- `http://127.0.0.1:5000/sitemap.xml`

---

## Project Structure

```text
.
├─ app.py
├─ requirements.txt
├─ README.md
├─ templates/
│  ├─ base.html
│  ├─ home.html
│  ├─ services.html
│  ├─ about.html
│  └─ contact.html
└─ static/
   ├─ favicon.svg
   ├─ css/
   │  └─ styles.css
   ├─ js/
   │  └─ script.js
   └─ images/
      └─ web-design-service.svg
```

---

## Where SEO Is Implemented

### Meta tags + OG tags
Located in `templates/base.html` (shared by all pages):

- `<title>` (dynamic per page)
- `meta name="description"`
- `meta name="keywords"`
- `meta name="viewport"`
- OG tags:
  - `og:title`
  - `og:description`
  - `og:image`
  - `og:url`

### Semantic HTML
Used across templates:
- `header`, `nav`, `main`, `section`, `article`, `footer`

### Headings
Each page uses:
- One `h1` (main title)
- `h2` for sections
- `h3` for subsections

### Images + alt text
Example image is in `static/images/web-design-service.svg` and includes an `alt` attribute in the template.

### robots.txt + sitemap.xml
Generated dynamically by Flask routes in `app.py`:
- `/robots.txt`
- `/sitemap.xml`

---

## Deliverables (How to Prepare)

### 1) Screenshot of page
Open `http://127.0.0.1:5000/` in your browser and take a screenshot of the rendered page.

### 2) Screenshot of page source (showing `<head>` tags)
In the browser:
- Right click → **View page source** (or press `Ctrl+U`)
- Take a screenshot showing the `<head>` section (meta + OG tags).

*(Optional but good)*: repeat for `/services`, `/about`, `/contact`.

### 3) ZIP file of the project
On Windows:
- Right click the project folder → **Send to → Compressed (zipped) folder**

Make sure the ZIP contains `app.py`, `requirements.txt`, `templates/`, and `static/`.

---

## Notes

- This project uses dynamic URLs for canonical/OG URLs based on the host (helpful for local + deployment environments).
- Update business info (company name, email, phone) inside templates if needed for your submission.

