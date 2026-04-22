from datetime import date

from flask import Flask, Response, render_template, request, url_for

app = Flask(__name__)


def render_page(template_name: str, endpoint: str, title: str, description: str) -> str:
    base_url = request.host_url.rstrip("/")
    canonical_url = f"{base_url}{url_for(endpoint)}"
    return render_template(
        template_name,
        page_title=title,
        page_description=description,
        canonical_url=canonical_url,
        og_title=title,
        og_description=description,
        og_image_url=f"{base_url}{url_for('static', filename='images/web-design-service.svg')}",
        current_endpoint=endpoint,
    )


@app.route("/")
def home() -> str:
    return render_page(
        "home.html",
        "home",
        "Home | Your Company",
        "Welcome to Your Company. We build SEO-friendly, modern websites for growing businesses.",
    )


@app.route("/services")
def services() -> str:
    return render_page(
        "services.html",
        "services",
        "Services | Your Company",
        "Explore web development, responsive design, and SEO optimization services by Your Company.",
    )


@app.route("/about")
def about() -> str:
    return render_page(
        "about.html",
        "about",
        "About Us | Your Company",
        "Learn about Your Company, our mission, and how we deliver fast and professional websites.",
    )


@app.route("/contact")
def contact() -> str:
    return render_page(
        "contact.html",
        "contact",
        "Contact | Your Company",
        "Contact Your Company to start your next web development or SEO optimization project.",
    )


@app.route("/robots.txt")
def robots() -> Response:
    base_url = request.host_url.rstrip("/")
    content = "\n".join(
        [
            "User-agent: *",
            "Allow: /",
            "",
            f"Sitemap: {base_url}{url_for('sitemap')}",
        ]
    )
    return Response(content, mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap() -> Response:
    base_url = request.host_url.rstrip("/")
    last_modified = date.today().isoformat()
    page_entries = [
        ("home", "monthly", "1.0"),
        ("services", "monthly", "0.9"),
        ("about", "monthly", "0.8"),
        ("contact", "monthly", "0.8"),
    ]
    urls_xml = []
    for endpoint, changefreq, priority in page_entries:
        urls_xml.append(
            f"""  <url>
    <loc>{base_url}{url_for(endpoint)}</loc>
    <lastmod>{last_modified}</lastmod>
    <changefreq>{changefreq}</changefreq>
    <priority>{priority}</priority>
  </url>"""
        )
    content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{''.join(urls_xml)}
</urlset>
"""
    return Response(content, mimetype="application/xml")


if __name__ == "__main__":
    app.run(debug=True)
