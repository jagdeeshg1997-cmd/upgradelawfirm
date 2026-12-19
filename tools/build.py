import os
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..") + "/"

P = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I = {
 "scale": P('<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>'),
 "landmark": P('<line x1="3" x2="21" y1="22" y2="22"/><line x1="6" x2="6" y1="18" y2="11"/><line x1="10" x2="10" y1="18" y2="11"/><line x1="14" x2="14" y1="18" y2="11"/><line x1="18" x2="18" y1="18" y2="11"/><polygon points="12 2 20 7 4 7"/>'),
 "copyright": P('<circle cx="12" cy="12" r="10"/><path d="M14.83 14.83a4 4 0 1 1 0-5.66"/>'),
 "gavel": P('<path d="m14.5 12.5-8 8a2.119 2.119 0 1 1-3-3l8-8"/><path d="m16 16 6-6"/><path d="m8 8 6-6"/><path d="m9 7 8 8"/><path d="m21 11-8-8"/>'),
 "file": P('<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>'),
 "bulb": P('<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>'),
 "tm": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="10"/><text x="12" y="15.6" text-anchor="middle" font-family="Jost, Arial, sans-serif" font-size="9.5" font-weight="700" fill="currentColor" stroke="none">TM</text></svg>',
 "home": P('<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>'),
 "search": P('<path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M4.268 21a2 2 0 0 0 1.727 1H18a2 2 0 0 0 2-2V7l-5-5H6a2 2 0 0 0-2 2v3"/><path d="m9 18-1.5-1.5"/><circle cx="5" cy="14" r="3"/>'),
 "pen": P('<path d="M12 20h9"/><path d="M16.376 3.622a1 1 0 0 1 3.002 3.002L7.368 18.635a2 2 0 0 1-.855.506l-2.872.838a.5.5 0 0 1-.62-.62l.838-2.872a2 2 0 0 1 .506-.854z"/>'),
 "building": P('<path d="M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18Z"/><path d="M6 12H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2"/><path d="M18 9h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-2"/><path d="M10 6h4"/><path d="M10 10h4"/><path d="M10 14h4"/><path d="M10 18h4"/>'),
 "phone": P('<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>'),
 "mail": P('<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>'),
 "pin": P('<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>'),
 "globe": P('<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>'),
 "check": P('<path d="M21.801 10A10 10 0 1 1 17 3.335"/><path d="m9 11 3 3L22 4"/>'),
 "shield": P('<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-.95c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>'),
 "target": P('<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>'),
 "users": P('<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>'),
 "clock": P('<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>'),
 "arrow": P('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>'),
 "menu": P('<line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="18" y2="18"/>'),
 "x": P('<path d="M18 6 6 18"/><path d="m6 6 12 12"/>'),
 "map": P('<path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/><path d="M15 5.764v15"/><path d="M9 3.236v15"/>'),
 "files": P('<path d="M20 7h-3a2 2 0 0 1-2-2V2"/><path d="M9 18a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h7l4 4v10a2 2 0 0 1-2 2Z"/><path d="M3 7.6v12.8A1.6 1.6 0 0 0 4.6 22h9.8"/>'),
 "grid": P('<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>'),
 "list": P('<rect width="8" height="4" x="8" y="2" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4"/><path d="M12 16h4"/><path d="M8 11h.01"/><path d="M8 16h.01"/>'),
 "printer": P('<path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6"/><rect x="6" y="14" width="12" height="8" rx="1"/>'),
 "award": P('<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>'),
 "briefcase": P('<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>'),
 "temple": P('<path d="M12 2v3"/><path d="M8 8h8l-1-3H9Z"/><path d="M4 22V11l8-3 8 3v11"/><path d="M2 22h20"/><path d="M9 22v-5a3 3 0 0 1 6 0v5"/>'),
 "fileup": P('<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="m9 15 2 2 4-4"/>'),
 "pentool": P('<path d="M15.707 21.293a1 1 0 0 1-1.414 0l-1.586-1.586a1 1 0 0 1 0-1.414l5.586-5.586a1 1 0 0 1 1.414 0l1.586 1.586a1 1 0 0 1 0 1.414z"/><path d="m18 13-1.375-6.874a1 1 0 0 0-.746-.776L3.235 2.028a1 1 0 0 0-1.207 1.207L5.35 15.879a1 1 0 0 0 .776.746L13 18"/><path d="m2.3 2.3 7.286 7.286"/><circle cx="11" cy="11" r="2"/>'),
 "receipt": P('<path d="M4 2v20l2-1 2 1 2-1 2 1 2-1 2 1 2-1 2 1V2l-2 1-2-1-2 1-2-1-2 1-2-1-2 1Z"/><path d="M16 8h-6a2 2 0 1 0 0 4h4a2 2 0 1 1 0 4H8"/><path d="M12 17.5v-11"/>'),
 "utensils": P('<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>'),
 "play": P('<polygon points="6 3 20 12 6 21 6 3"/>'),
 "chevl": P('<path d="m15 18-6-6 6-6"/>'),
 "chevr": P('<path d="m9 18 6-6-6-6"/>'),
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.07-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.08c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.62.71.23 1.36.2 1.87.12.57-.08 1.76-.72 2.01-1.42.25-.7.25-1.29.17-1.42-.07-.12-.27-.2-.57-.35M12.05 21.5h-.01a9.4 9.4 0 0 1-4.8-1.32l-.34-.2-3.57.94.95-3.48-.22-.36a9.4 9.4 0 0 1-1.44-5.02c0-5.2 4.24-9.44 9.45-9.44a9.38 9.38 0 0 1 6.68 2.77 9.38 9.38 0 0 1 2.76 6.68c0 5.21-4.24 9.44-9.45 9.44m8.04-17.48A11.3 11.3 0 0 0 12.04.7C5.78.7.68 5.8.68 12.06c0 2 .52 3.96 1.52 5.68L.6 23.6l6-1.57a11.3 11.3 0 0 0 5.43 1.38h.01c6.26 0 11.36-5.1 11.36-11.36 0-3.03-1.18-5.89-3.32-8.03"/></svg>',
}
CATS = [("ip", "Intellectual Property"), ("lit", "Litigation & Tribunals"), ("prop", "Property & Documentation"), ("biz", "Business & Compliance")]
CHEV = '<svg class="hero-chevrons" viewBox="0 0 200 200" fill="currentColor" aria-hidden="true"><path d="M20 80 100 20l80 60v34l-80-58-80 58z"/><path d="M20 150 100 90l80 60v34l-80-58-80 58z"/></svg>'

PHONE_DISPLAY = "+91 76048 33814"
PHONE_TEL = "+917604833814"
WA = "917604833814"
# Firm email: leave empty to hide every email link; set it (e.g. "contact@upgradelawfirm.in") and rebuild to show it everywhere.
EMAIL = ""
E = lambda html: html if EMAIL else ""
ADDRESS = "No. 95/1, Taluk Office Road,<br>Hosur – 635109, Tamil Nadu"
SITE = "https://www.upgradelaw.in"
CITIES = ["Hosur", "Bangalore", "Chennai", "Coimbatore", "Salem", "Madurai", "Dharmapuri", "Dindigul", "Mysore"]
HOURS = "Monday – Saturday, 9.30 AM – 6.30 PM"
LEAD = dict(name="M. Vijaybalaji", quals="BBA., LL.B. (Hons.), MBL., MBA.", roles=["Advocate, Madras High Court", "Trademark Attorney"],
            bio="Leads the firm's work in intellectual property, High Court cases, civil and tribunal matters, property law and business registrations.")
# Team: no phone numbers by design. To add a photo, save it as assets/img/team/<slug>.jpg (slug = name in lower case with hyphens, e.g. m-rajasekhar.jpg).
TEAM = [
 dict(name="Mr. M Rajasekhar", role="Advocate", city="Hosur"),
 dict(name="Mrs. Swetha Shree B", role="Advocate", city="Hosur"),
 dict(name="Mr. Vineeth Immanuel Sekar K", role="Lawyer", city="Hosur"),
 dict(name="Mr. N Arvind Raj", role="Advocate", city="Bangalore"),
 dict(name="Mr. S Ashokkumar Kalidasan", role="Advocate", city="Madurai"),
 dict(name="Mr. Dharaammanish S", role="Advocate", city="Dharmapuri"),
 dict(name="Mr. Cyril Clementis", role="Advocate", city="Mysore"),
 dict(name="Mr. Sudhis Bala Guru", role="Advocate", city="Chennai"),
]

PRACTICES = [
 dict(id="trademark", cat="ip", icon="tm", title="Trademark Registration", short="Protect your brand identity.",
      items=["Search", "Filing", "Objections", "Oppositions", "Rectification", "Assignment", "Renewal"]),
 dict(id="copyright", cat="ip", icon="copyright", title="Copyright Registration", short="Protect your creative works.",
      items=["Registration", "Assignments", "Licensing", "Infringement actions", "Advisory"]),
 dict(id="patent", cat="ip", icon="bulb", title="Patent Registration", short="Protect your innovation.",
      items=["Search", "Filing", "Prosecution", "Objections", "Grants", "IP advisory"]),
 dict(id="design", cat="ip", icon="pentool", title="Design Registration", short="Protect the unique look of your products.",
      items=["Design registration"]),
 dict(id="high-court", cat="lit", icon="landmark", title="High Court Cases", short="Legal representation in High Court matters.",
      items=["Writ petitions", "Appeals", "Review petitions", "Bail petitions", "Public interest litigation", "And more"]),
 dict(id="civil", cat="lit", icon="scale", title="Civil Cases", short="Practical, results-driven litigation for individuals and businesses.",
      items=["Litigation", "Contracts", "Property disputes", "Injunctions", "Court process", "And more"]),
 dict(id="drt", cat="lit", icon="gavel", title="DRT / DRAT Cases", short="Representation before the Debts Recovery Tribunal and the Debts Recovery Appellate Tribunal.",
      items=["Debts Recovery Tribunal (DRT)", "Debts Recovery Appellate Tribunal (DRAT)"]),
 dict(id="property", cat="prop", icon="home", title="Property Title Verification & Legal Opinion", short="Clear title before you buy, sell or lend against land.",
      items=["Property title verification", "Legal opinion", "Sale & purchase due diligence", "Land registration process in Tamil Nadu & Karnataka"]),
 dict(id="contracts", cat="prop", icon="pen", title="Contracts & Agreements", short="Well-drafted documents that prevent disputes later.",
      items=["Drafting of all types of agreements", "Review of contracts & agreements"]),
 dict(id="business-registration", cat="biz", icon="building", title="Business Registration", short="Start your business on the right legal footing.",
      items=["Partnership firm registration", "Private limited company", "LLP registration", "Public limited company registration", "One Person Company (OPC) registration", "Section 8 company registration", "Nidhi company", "NBFC (Non-Banking Financial Company)", "Society registration", "Trust registration", "Startup India registration"]),
 dict(id="tax", cat="biz", icon="receipt", title="Tax & Compliance", short="GST registration and income tax filing.",
      items=["GST registration", "Income tax filing (individual)", "Income tax filing (non-individual)"]),
 dict(id="fssai", cat="biz", icon="utensils", title="FSSAI Registration & License", short="Food business registration and licensing.",
      items=["FSSAI registration (basic)", "FSSAI state license", "FSSAI central license"]),
 dict(id="registrations", cat="biz", icon="award", title="Other Registrations & Certifications", short="Licences and certificates for trade and export.",
      items=["Import Export Code (IEC) registration", "APEDA registration", "AEPC registration", "Barcode registration", "Legal metrology certification", "ISO certification (individual)", "ISO certification (non-individual)", "Digital Signature Certificate (DSC)"]),
 dict(id="corporate", cat="biz", icon="briefcase", title="Corporate Legal Services", short="Legal support for startups, businesses and corporates.",
      items=["Corporate legal services", "Contracts & agreements for businesses", "Trademark, patent & copyright protection for businesses"]),
]
SERVICE_OPTIONS = [p["title"] for p in PRACTICES] + ["Other / not sure"]

NAV = [("index.html", "Home"), ("about.html", "About"), ("practice-areas.html", "Services"), ("team.html", "Our Team"), ("careers.html", "Careers"), ("contact.html", "Contact")]

def head(title, desc, page):
    canon = SITE + "/" + ("" if page == "index.html" else page)
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Multi-page corporate website for a law firm in Hosur, Tamil Nadu. Visitors browse practice areas such as trademark, patent, civil and High Court work, tick off a land legal opinion document checklist, read FAQs and send a consultation request. Charcoal, white and sky blue design with a dropdown menu, tabs and accordions.">
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#211f20">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/badge.png">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Jost:wght@400;500;600;700&display=swap" rel="stylesheet">
<meta name="color-scheme" content="only light">
<link rel="stylesheet" href="assets/css/styles.css?v=20261219c">
</head>
<body data-page="{page.replace('.html', '')}">
<a class="skip-link" href="#main">Skip to content</a>
'''

def header(page):
    def link(h, t):
        cur = ' aria-current="page"' if h == page else ''
        if h == "practice-areas.html":
            cols = ""
            for cid, cname in CATS:
                items = "".join(f'<li><a href="practice-areas.html#{p["id"]}"><span class="mi">{I[p["icon"]]}</span><span><strong>{p["title"]}</strong><small>{p["short"]}</small></span></a></li>' for p in PRACTICES if p["cat"] == cid)
                if cid == "prop":
                    items += f'<li><a href="land-legal-opinion.html"><span class="mi">{I["list"]}</span><span><strong>Land Legal Opinion Checklist</strong><small>Documents required</small></span></a></li>'
                cols += f'<div class="mega-col"><p class="mega-h">{cname}</p><ul>{items}</ul></div>'
            return (f'<div class="has-mega"><a href="{h}"{cur} class="nav-link">{t}</a>'
                    f'<button class="mega-toggle" type="button" aria-expanded="false" aria-controls="mega" aria-label="Show services"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>'
                    f'<div class="mega" id="mega"><div class="mega-cols">{cols}</div><div class="mega-foot"><span>Not sure which service you need?</span><a class="btn btn--dark" href="contact.html">Talk to us {I["arrow"]}</a></div></div></div>')
        return f'<a href="{h}"{cur} class="nav-link">{t}</a>'
    links = "\n      ".join(link(h, t) for h, t in NAV)
    return f"""<div class="scroll-progress" aria-hidden="true"><span></span></div>
<div class="topbar" data-zone="topbar">
  <div class="container topbar-inner">
    <span class="topbar-loc">{I["clock"]}{HOURS}</span>
    <div class="topbar-links">
      <a href="tel:{PHONE_TEL}">{I["phone"]}{PHONE_DISPLAY}</a>
      {E(f'<a href="mailto:{EMAIL}">{I["mail"]}{EMAIL}</a>')}
      <a href="https://wa.me/{WA}" target="_blank" rel="noopener">{I["wa"]}WhatsApp</a>
    </div>
  </div>
</div>
<header class="site-header" data-zone="header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="Upgrade Law Firm home"><img src="assets/img/logo.svg" alt="Upgrade Law Firm" width="280" height="40"></a>
    <nav class="nav" id="site-nav" aria-label="Main">
      {links}
      <a class="btn btn--dark nav-cta-mobile" href="contact.html">Book a consultation</a>
    </nav>
    <div class="header-cta">
      <a class="btn btn--dark" href="contact.html">Book a consultation</a>
      <button class="menu-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu"><span class="i-menu">{I["menu"]}</span><span class="i-close" style="display:none">{I["x"]}</span></button>
    </div>
  </div>
</header>
"""


def footer():
    plist = "\n".join(f'<li><a href="practice-areas.html#{p["id"]}">{p["title"].replace(" & Legal Opinion","")}</a></li>' for p in PRACTICES[:7])
    return f'''<footer class="site-footer" data-zone="footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-brand">
          <img src="assets/img/badge.png" alt="" width="72" height="72" loading="lazy">
          <div><strong>UPGRADE <span>LAW FIRM</span></strong><em>Where law meets solution</em></div>
        </div>
        <p>A client-focused legal practice delivering practical, effective and results-driven solutions with integrity, confidentiality and personalised service.</p>
      </div>
      <div>
        <h4>Practice areas</h4>
        <ul>{plist}</ul>
      </div>
      <div>
        <h4>The firm</h4>
        <ul>
          <li><a href="about.html">About us</a></li>
          <li><a href="team.html">Our team</a></li>
          <li><a href="land-legal-opinion.html">Documents for legal opinion</a></li>
          <li><a href="careers.html">Careers</a></li>
          <li><a href="contact.html">Contact &amp; consultation</a></li>
        </ul>
        <h4 style="margin-top:1.75rem">Our presence</h4>
        <p style="margin:0">{" · ".join(CITIES)}</p>
      </div>
      <div>
        <h4>Contact</h4>
        <ul class="footer-contact">
          <li>{I["phone"]}<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          {E(f'<li>{I["mail"]}<a href="mailto:{EMAIL}">{EMAIL}</a></li>')}
          <li>{I["pin"]}<span>{ADDRESS}</span></li>
          <li>{I["clock"]}<span>{HOURS}</span></li>
          <li>{I["globe"]}<a href="{SITE}">www.upgradelaw.in</a></li>
        </ul>
      </div>
    </div>
    <p class="footer-disclaimer"><strong>Disclaimer:</strong> As per the rules of the Bar Council of India, advocates are not permitted to solicit work or advertise. The content of this website is for general information only and does not constitute legal advice or create an advocate–client relationship. Visitors should seek specific legal advice for their circumstances.</p>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Upgrade Law Firm. All rights reserved.</span>
      <a class="site-credit" href="https://www.webappstudio.in" target="_blank" rel="noopener" data-track="credit_click"><span>Designed and developed by</span><img src="assets/img/webapp-studio.svg" alt="Webapp Studio" width="114" height="24"></a>
    </div>
  </div>
</footer>
<button class="to-top" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m18 15-6-6-6 6"/></svg></button>
<div class="float-actions" data-zone="floating-buttons">
  <a class="fa-call" href="tel:{PHONE_TEL}" aria-label="Call Upgrade Law Firm">{I["phone"]}</a>
  <a class="fa-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{I["wa"]}</a>
</div>
<div class="disclaimer" id="disclaimer" role="dialog" aria-modal="true" aria-labelledby="disclaimer-title" hidden>
  <div class="disclaimer-box">
    <span class="eyebrow">Bar Council of India</span>
    <h2 id="disclaimer-title">Disclaimer</h2>
    <p>The Bar Council of India does not permit advocates to solicit work or advertise. By clicking “I agree”, you acknowledge that:</p>
    <ul>
      <li>There has been no advertisement, personal communication, solicitation, invitation or inducement of any sort from Upgrade Law Firm or its members to solicit work through this website.</li>
      <li>You wish to gain more information about Upgrade Law Firm for your own information and use.</li>
      <li>The information on this website is not legal advice, and no advocate–client relationship is created by using it.</li>
      <li>Upgrade Law Firm is not liable for any action taken on the basis of information on this website.</li>
    </ul>
    <div class="btn-row" style="margin-top:1.5rem">
      <button class="btn btn--dark" type="button" data-agree>I agree</button>
      <a class="btn btn--outline" href="https://www.google.com">Leave site</a>
    </div>
  </div>
</div>
<script src="assets/js/main.js?v=20261219c" defer></script>
</body>
</html>
'''

def cta():
    return f'''<section class="section cta-section" style="padding-top:0" data-zone="cta-band">
  <div class="container">
    <div class="cta-band reveal">
      <div>
        <h2>Discuss your matter with us</h2>
        <p>Share a few details and we will get back to you to schedule a consultation at our Hosur office or by phone.</p>
      </div>
      <div class="btn-row">
        <a class="btn btn--primary" href="contact.html">Book a consultation {I["arrow"]}</a>
        <a class="btn btn--outline-light" href="tel:{PHONE_TEL}">{I["phone"]} Call now</a>
      </div>
    </div>
  </div>
</section>
'''

def page_hero(crumb, eyebrow, h1, p):
    return f'''<section class="page-hero">
  <div class="container">
    <span class="eyebrow">{eyebrow}</span>
    <h1>{h1}</h1>
    <p>{p}</p>
  </div>
</section>
'''

WHY = [("users", "Experienced legal professionals", "A team of advocates across Tamil Nadu and Karnataka, led by an Advocate of the Madras High Court."),
       ("award", "Specialised in IP rights & High Court cases", "Trademark, copyright, patent and design work, alongside High Court and civil practice."),
       ("target", "End-to-end legal solutions", "From business registration and compliance to contracts, property and litigation."),
       ("clock", "Timely, transparent & reliable", "Clear advice, honest assessment and regular updates at every stage.")]

def why_section():
    items = "\n".join(f'<div class="why-item reveal"><div class="icon-box">{I[i]}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in WHY)
    return f'''<section class="section section--dark" aria-labelledby="why-h">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">Why choose us</span>
      <h2 id="why-h">Your rights. Our expertise. Your success.</h2>
      <p class="lead">Pan India support, with personal attention on every matter.</p>
    </div>
    <div class="why-grid">{items}</div>
  </div>
</section>
'''

def presence_section(alt=True):
    lis = "\n".join(f'<li class="{"is-hq" if c=="Hosur" else ""}">{I["pin"]}{c}{" <small>Head office</small>" if c=="Hosur" else ""}</li>' for c in CITIES)
    return f'''<section class="section{" section--alt" if alt else ""}" aria-labelledby="presence-h">
  <div class="container">
    <div class="section-head section-head--center reveal">
      <span class="eyebrow">Our presence</span>
      <h2 id="presence-h">Serving clients across Tamil Nadu and Karnataka</h2>
      <p class="lead">Head office in Hosur, with offices and advocates across these cities and pan India support.</p>
    </div>
    <ul class="presence reveal">{lis}</ul>
  </div>
</section>
'''

def write(name, body, title, desc):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(head(title, desc, name) + header(name) + '<main id="main">\n' + body + '</main>\n' + footer())

# ---------- TEAM ----------
import re as _re
def slug(n): return _re.sub(r"[^a-z0-9]+", "-", n.lower().replace("mr.", "").replace("mrs.", "")).strip("-")
def initials(n):
    parts = n.replace("Mr. ", "").replace("Mrs. ", "").replace(".", " ").split()
    return "".join(p[0] for p in parts[:2]).upper()

def avatar(name, cls=""):
    return f'<div class="avatar {cls}" data-photo="assets/img/team/{slug(name)}.jpg" data-alt="{name}"><span class="avatar-initials" aria-hidden="true">{initials(name)}</span></div>'

def member_card(m, n):
    return f'''<article class="team-card reveal" data-city="{m["city"]}" data-index="{n}">
  {avatar(m["name"])}
  <div class="team-body">
    <h3>{m["name"]}</h3>
    <p class="team-role">{m["role"]}</p>
    <p class="team-city">{I["pin"]}{m["city"]}</p>
  </div>
</article>'''

def lead_card():
    return f'''<article class="team-lead reveal" data-index="0">
  {avatar(LEAD["name"], "avatar--lead")}
  <div class="team-lead-body">
    <span class="eyebrow">Head of the firm</span>
    <h2>{LEAD["name"]}</h2>
    <p class="team-quals">{LEAD["quals"]}</p>
    <ul class="team-tags">{"".join(f"<li>{r}</li>" for r in LEAD["roles"])}</ul>
    <p>{LEAD["bio"]}</p>
  </div>
</article>'''

cities_in_team = []
for m in TEAM:
    if m["city"] not in cities_in_team: cities_in_team.append(m["city"])
tchips = '<button class="chip is-active" type="button" data-tfilter="all" aria-pressed="true">All locations</button>' + "".join(f'<button class="chip" type="button" data-tfilter="{c}" aria-pressed="false">{c}</button>' for c in cities_in_team)
cards = "\n".join(member_card(m, n) for n, m in enumerate(TEAM, 1))
team = page_hero("Our Team", "Our team", "Advocates across Tamil Nadu and Karnataka", "A team of advocates led by M. Vijaybalaji, Advocate, Madras High Court and Trademark Attorney.") + f'''
<section class="section section--alt">
  <div class="container">
    {lead_card()}
    <div class="team-toolbar reveal">
      <div class="filter-bar" role="group" aria-label="Filter team by location" style="margin:0;padding:0;border:0">{tchips}</div>
      <button class="btn btn--dark" type="button" data-present>{I["play"]} Present team</button>
    </div>
    <p class="team-count" aria-live="polite"></p>
    <div class="team-grid">{cards}</div>
  </div>
</section>
<div class="present" id="present" role="dialog" aria-modal="true" aria-label="Team presentation" hidden>
  <div class="present-top">
    <img src="assets/img/logo.svg" alt="Upgrade Law Firm" class="present-logo" width="260" height="37">
    <span class="present-count" aria-live="polite"></span>
    <button class="present-close" type="button" aria-label="Close presentation">{I["x"]}</button>
  </div>
  <div class="present-stage"></div>
  <div class="present-nav">
    <button class="present-btn" type="button" data-prev aria-label="Previous">{I["chevl"]}</button>
    <div class="present-dots"></div>
    <button class="present-btn" type="button" data-next aria-label="Next">{I["chevr"]}</button>
  </div>
</div>
{cta()}
'''
write("team.html", team, "Our Team | Upgrade Law Firm",
      "Meet the advocates of Upgrade Law Firm, led by M. Vijaybalaji, Advocate, Madras High Court and Trademark Attorney, with advocates in Hosur, Bangalore, Chennai, Madurai, Dharmapuri and Mysore.")


# ---------- HOME ----------
CHEVR = '<svg class="ex-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>'
tabs = "".join(f'<button class="ex-tab" role="tab" type="button" id="tab-{p["id"]}" aria-controls="panel-{p["id"]}" aria-selected="{"true" if n == 0 else "false"}" tabindex="{0 if n == 0 else -1}"><span class="ex-ico">{I[p["icon"]]}</span><span>{p["title"]}</span>{CHEVR}</button>' for n, p in enumerate(PRACTICES))
panels = ""
for n, p in enumerate(PRACTICES):
    lis = "".join(f'<li>{I["check"]}<span>{x}</span></li>' for x in p["items"])
    q = p["title"].replace("&", "%26").replace(" ", "%20")
    hid = "" if n == 0 else " hidden"
    panels += (f'<div class="ex-panel" role="tabpanel" id="panel-{p["id"]}" aria-labelledby="tab-{p["id"]}" tabindex="0"{hid}>'
               f'<div class="ex-panel-head"><div class="icon-box icon-box--lg">{I[p["icon"]]}</div><span class="ex-cat">{dict(CATS)[p["cat"]]}</span></div>'
               f'<h3>{p["title"]}</h3><p class="lead">{p["short"]}</p><ul class="check-list">{lis}</ul>'
               f'<div class="btn-row" style="margin-top:2rem"><a class="btn btn--dark" href="contact.html?service={q}">Enquire now {I["arrow"]}</a><a class="btn btn--outline" href="practice-areas.html#{p["id"]}">Full details</a></div></div>')
counts = {c: sum(1 for p in PRACTICES if p["cat"] == c) for c, _ in CATS}
schips = f'<button class="seg is-active" type="button" data-sfilter="all" aria-pressed="true">All services <span>{len(PRACTICES)}</span></button>' + "".join(f'<button class="seg" type="button" data-sfilter="{c}" aria-pressed="false">{n} <span>{counts[c]}</span></button>' for c, n in CATS)
scards = "".join(f'<a class="svc reveal" href="practice-areas.html#{p["id"]}" data-cat="{p["cat"]}"><span class="svc-ico">{I[p["icon"]]}</span><span class="svc-text"><strong>{p["title"]}</strong><small>{p["short"]}</small></span><span class="svc-go" aria-hidden="true">{I["arrow"]}</span></a>' for p in PRACTICES)
explorer = f'<div class="seg-bar reveal" role="group" aria-label="Filter services by category">{schips}</div><div class="svc-grid">{scards}</div>'

STEPS = [("phone", "Reach out", "Call, WhatsApp or send the consultation form with a short note about your matter."),
         ("files", "Share documents", "Send the relevant papers as PDFs or clear scans so we can study the facts."),
         ("search", "Review & advice", "We examine the documents and the law, and explain your options and the way forward."),
         ("gavel", "Action & representation", "We file, draft, negotiate or appear for you, and keep you updated at every step.")]
steps = "".join(f'<li class="step reveal"><div class="step-icon">{I[i]}</div><span class="step-num">Step {n}</span><h3>{t}</h3><p>{d}</p></li>' for n, (i, t, d) in enumerate(STEPS, 1))

FAQ = [("Which services does Upgrade Law Firm offer?", "Trademark, copyright, patent and design registration; High Court, civil and DRT/DRAT cases; property title verification and legal opinions; contracts and agreements; business registrations such as companies, LLPs, partnerships, trusts and societies; GST and income tax; FSSAI; and registrations such as IEC, APEDA, ISO and digital signatures."),
       ("Do you take matters outside Hosur?", "Yes. Our head office is in Hosur, we have advocates and offices in " + ", ".join(CITIES[1:-1]) + " and " + CITIES[-1] + ", and we offer pan India support."),
       ("What do I need for a land legal opinion?", 'The current sale deed, an encumbrance certificate from 01.01.1975 to date, patta and chitta, all parent documents, the FMB sketch, the UDR A-Register extract, a no-temple certificate and layout approval details. The <a href="land-legal-opinion.html">full checklist</a> lists everything, including the property details we need.'),
       ("Can I send documents online?", "Yes. Documents can be sent as PDFs or clear scanned copies by WhatsApp" + (" or email" if EMAIL else "") + ". Please make sure they are the latest, complete and legible copies."),
       ("Is my information kept confidential?", "Yes. Confidentiality is central to our practice. For your first message a short description is enough; we discuss the details privately during the consultation."),
       ("What are your working hours?", "Our office is open " + HOURS + "."),
       ("How do I book a consultation?", "Call us on " + PHONE_DISPLAY + ', message us on WhatsApp, or use the <a href="contact.html">consultation form</a> and we will get back to you to fix a time.')]
faq = "".join(f'<details class="faq-item reveal"{" open" if n == 0 else ""}><summary><span>{q}</span><span class="faq-icon" aria-hidden="true"></span></summary><div class="faq-body"><p>{a}</p></div></details>' for n, (q, a) in enumerate(FAQ))

home = f'''<section class="hero" data-zone="hero">
  {CHEV}
  <div class="container hero-inner">
    <div>
      <span class="eyebrow">Your trusted legal partner for business &amp; life</span>
      <h1>Protecting your ideas. <span class="accent">Defending your rights.</span></h1>
      <p class="lead">Professional legal solutions for individuals, startups, businesses and corporates: intellectual property, High Court and civil cases, property law, business registrations and compliance.</p>
      <div class="btn-row">
        <a class="btn btn--primary" href="contact.html">Book a consultation {I["arrow"]}</a>
        <a class="btn btn--outline-light" href="practice-areas.html">Our services</a>
      </div>
      <ul class="hero-values" aria-label="Our values"><li>Trust</li><li>Expertise</li><li>Solutions</li></ul>
    </div>
    <div class="hero-badge"><span class="orbit orbit--1" aria-hidden="true"><i></i></span><span class="orbit orbit--2" aria-hidden="true"><i></i><i></i></span><span class="orbit orbit--3" aria-hidden="true"><i></i></span><img src="assets/img/badge.png" alt="Upgrade Law Firm emblem" width="360" height="360" fetchpriority="high"></div>
  </div>
</section>
<section class="cred-strip" aria-label="Highlights">
  <div class="container cred-grid">
    <div class="cred-item">{I["award"]}<div><strong>IP specialists</strong><span>Trademark, copyright, patent &amp; design</span></div></div>
    <div class="cred-item">{I["landmark"]}<div><strong>Madras High Court</strong><span>Writs, appeals &amp; bail</span></div></div>
    <div class="cred-item">{I["gavel"]}<div><strong>Business registrations</strong><span>Company, GST, FSSAI &amp; more</span></div></div>
    <div class="cred-item">{I["pin"]}<div><strong>{len(CITIES)} cities</strong><span>Pan India support</span></div></div>
  </div>
</section>

<section class="section" aria-labelledby="about-h">
  <div class="container split">
    <div class="reveal">
      <span class="eyebrow">About the firm</span>
      <h2 id="about-h">Your legal partner for a secure tomorrow</h2>
      <p class="lead">We combine legal excellence with a commitment to integrity, confidentiality and personalised service.</p>
      <p>From registering your brand to defending your property and rights in court, we give clear, practical advice and see every matter through. Our approach is simple: protect, advise and empower.</p>
      <div class="pillars">
        <div class="pillar"><div class="icon-box">{I["users"]}</div><div><strong>Client-focused approach</strong><span>Your goals shape our strategy</span></div></div>
        <div class="pillar"><div class="icon-box">{I["target"]}</div><div><strong>Results-driven solutions</strong><span>Practical, effective outcomes</span></div></div>
        <div class="pillar"><div class="icon-box">{I["briefcase"]}</div><div><strong>Experienced &amp; dedicated</strong><span>Personal attention on every file</span></div></div>
        <div class="pillar"><div class="icon-box">{I["shield"]}</div><div><strong>Ethical practice</strong><span>Integrity and confidentiality</span></div></div>
      </div>
      <a class="btn btn--outline" href="about.html" style="margin-top:2rem">More about us {I["arrow"]}</a>
    </div>
    <div class="profile-card reveal">
      <figure class="profile-photo"><img src="assets/img/team/m-vijaybalaji-portrait.jpg" alt="M. Vijaybalaji" width="800" height="1000" loading="lazy"></figure>
      <div class="profile-body">
      <h3>M. Vijaybalaji</h3>
      <p class="role">Advocate, Madras High Court · Trademark Attorney</p>
      <p class="quals">BBA., LL.B. (Hons.), MBL., MBA.</p>
      <ul>
        {E(f'<li>{I["mail"]}<a href="mailto:{EMAIL}">{EMAIL}</a></li>')}
        <li>{I["pin"]}<span>{ADDRESS}</span></li>
      </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section--alt" aria-labelledby="exp-h">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">Our expertise</span>
      <h2 id="exp-h">Our services</h2>
      <p class="lead">Choose a category or open any service for full details.</p>
    </div>
    {explorer}
  </div>
</section>

{why_section()}

<section class="section" aria-labelledby="process-h">
  <div class="container">
    <div class="section-head section-head--center reveal">
      <span class="eyebrow">How we work</span>
      <h2 id="process-h">From first call to final outcome</h2>
      <p class="lead">A clear, simple process so you always know what happens next.</p>
    </div>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section class="section" style="padding-top:0" aria-labelledby="llo-h">
  <div class="container">
    <div class="feature reveal">
      <div>
        <span class="eyebrow">Land legal opinion · Hosur, Krishnagiri District</span>
        <h2 id="llo-h">Buying land? Verify the title first.</h2>
        <p class="lead">We issue a legal opinion after verifying the title chain, registration and revenue records, encumbrances, survey particulars and layout status.</p>
        <p>See the full list of documents to provide for a complete title verification.</p>
        <div class="btn-row">
          <a class="btn btn--dark" href="land-legal-opinion.html">View document checklist {I["arrow"]}</a>
          <a class="btn btn--outline" href="contact.html?service=Property%20Title%20Verification%20%26%20Legal%20Opinion">Request an opinion</a>
        </div>
      </div>
      <ol class="mini-list" aria-label="Key documents">
        <li>Current Sale Deed / Title Deed</li>
        <li>Encumbrance Certificate from 1975</li>
        <li>Latest Patta &amp; Chitta</li>
        <li>All mother / parent documents</li>
        <li>FMB sketch &amp; UDR A-Register extract</li>
      </ol>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" aria-labelledby="team-h">
  <div class="container">
    <div class="section-head reveal" style="display:flex;justify-content:space-between;align-items:end;gap:1.5rem;flex-wrap:wrap;max-width:none">
      <div style="max-width:640px"><span class="eyebrow">Our team</span><h2 id="team-h">Advocates you can rely on</h2><p class="lead" style="margin:0">Led by M. Vijaybalaji, Advocate, Madras High Court, with advocates in {", ".join(list(dict.fromkeys(m["city"] for m in TEAM))[:-1])} and {list(dict.fromkeys(m["city"] for m in TEAM))[-1]}.</p></div>
      <a class="btn btn--dark" href="team.html">Meet the full team {I["arrow"]}</a>
    </div>
    <div class="team-grid team-grid--preview">{"".join(member_card(m, n) for n, m in enumerate(TEAM[:4], 1))}</div>
  </div>
</section>

{presence_section()}

<section class="section" aria-labelledby="faq-h">
  <div class="container split split--top">
    <div class="reveal">
      <span class="eyebrow">FAQ</span>
      <h2 id="faq-h">Common questions</h2>
      <p class="lead">Quick answers before you get in touch. Can't find yours? Ask us directly.</p>
      <div class="btn-row" style="margin-top:1.5rem"><a class="btn btn--dark" href="contact.html">Ask a question {I["arrow"]}</a><a class="btn btn--outline" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I["wa"]} WhatsApp</a></div>
    </div>
    <div class="faq">{faq}</div>
  </div>
</section>
'''
# fix: CTA after presence needs white bg spacer; simpler: put CTA inside alt bg
home = home.replace('<div style="height:clamp(4rem,9vw,7rem)" class="section--alt" aria-hidden="true"></div>\n', '')
home += cta()
write("index.html", home, "Upgrade Law Firm | Advocate & Trademark Attorney in Hosur",
      "Upgrade Law Firm, Hosur: trademark, patent and copyright services, civil cases, DRT/DRAT, High Court practice, property title verification and land legal opinions.")

# ---------- ABOUT ----------
about = page_hero("About", "About us", "A client-focused practice built on trust", "Upgrade Law Firm delivers practical, effective and results-driven legal solutions, combining legal excellence with integrity, confidentiality and personalised service.") + f'''
<section class="section" aria-labelledby="story-h">
  <div class="container split split--top">
    <div class="reveal">
      <span class="eyebrow">Who we are</span>
      <h2 id="story-h">Protect. Advise. Empower.</h2>
      <p class="lead">Protect your brand. Secure your rights. Resolve with confidence. We help individuals, startups, businesses and corporates protect what they have built.</p>
      <p>With its head office in Hosur and advocates across Tamil Nadu and Karnataka, the firm handles intellectual property, High Court and civil cases, Debts Recovery Tribunal matters, property title verification, business registrations and compliance.</p>
      <p>Every client gets direct access to the advocate handling their matter, honest advice on where they stand, and steady communication until the work is done.</p>
    </div>
    <div class="profile-card reveal">
      <figure class="profile-photo"><img src="assets/img/team/m-vijaybalaji-portrait.jpg" alt="M. Vijaybalaji" width="800" height="1000" loading="lazy"></figure>
      <div class="profile-body">
      <h3>M. Vijaybalaji</h3>
      <p class="role">Advocate, Madras High Court · Trademark Attorney</p>
      <p class="quals">BBA., LL.B. (Hons.), MBL., MBA.</p>
      <p style="color:var(--color-on-dark-muted)">Qualified in business administration, law, business law and management, with a practice covering intellectual property, civil, tribunal, High Court and property matters.</p>
      <ul>
        {E(f'<li>{I["mail"]}<a href="mailto:{EMAIL}">{EMAIL}</a></li>')}
      </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section--alt" aria-labelledby="values-h">
  <div class="container">
    <div class="section-head section-head--center reveal">
      <span class="eyebrow">Our commitment</span>
      <h2 id="values-h">Your rights. Our expertise. Your success.</h2>
    </div>
    <div class="value-grid">
      <div class="value reveal"><div class="icon-box">{I["shield"]}</div><h3>Trust</h3><p>Transparent, ethical practice and complete confidentiality in every matter we handle.</p></div>
      <div class="value reveal"><div class="icon-box">{I["award"]}</div><h3>Expertise</h3><p>Focused knowledge of IP, civil, tribunal and property law, applied to your specific situation.</p></div>
      <div class="value reveal"><div class="icon-box">{I["target"]}</div><h3>Solutions</h3><p>Practical outcomes over paperwork: advice you can act on and representation that moves things forward.</p></div>
    </div>
  </div>
</section>

{why_section()}
{presence_section(alt=False)}
{cta()}
'''
write("about.html", about, "About Us | Upgrade Law Firm, Hosur",
      "About Upgrade Law Firm and founder M. Vijaybalaji, Advocate & Trademark Attorney (BBA., LL.B. (Hons.), MBL., MBA.), Hosur, Tamil Nadu.")

# ---------- PRACTICE AREAS ----------
blocks = ""
for n, p in enumerate(PRACTICES, 1):
    lis = "".join(f'<li>{I["check"]}<span>{x}</span></li>' for x in p["items"])
    q = p["title"].replace("&", "%26").replace(" ", "%20")
    blocks += f'''<article class="practice-block reveal" id="{p["id"]}" data-cat="{p["cat"]}" data-service-name="{p["title"]}">
  <div class="practice-title">
    <div class="icon-box">{I[p["icon"]]}</div>
    <span class="num">{n:02d}</span>
    <h2>{p["title"]}</h2>
  </div>
  <div>
    <p class="lead">{p["short"]}</p>
    <ul class="check-list">{lis}</ul>
    <div class="btn-row" style="margin-top:1.75rem"><a class="btn btn--outline" href="contact.html?service={q}">Enquire now {I["arrow"]}</a>{'<a class="btn btn--dark" href="land-legal-opinion.html">' + I["list"] + ' Documents checklist</a>' if p["id"] == "property" else ""}</div>
  </div>
</article>
'''
chips = '<button class="chip is-active" type="button" data-filter="all" aria-pressed="true">All services</button>' + "".join(f'<button class="chip" type="button" data-filter="{c}" aria-pressed="false">{n}</button>' for c, n in CATS)
side = "".join(f'<li data-cat="{p["cat"]}"><a href="#{p["id"]}">{p["title"]}</a></li>' for p in PRACTICES)
practice = page_hero("Practice Areas", "Our expertise", "Our services", "Intellectual property, litigation, tribunal and property law services for individuals and businesses.") + f"""
<section class="section">
  <div class="container">
    <div class="filter-bar reveal" role="group" aria-label="Filter practice areas">{chips}<span class="filter-count" aria-live="polite"></span></div>
    <div class="practice-layout">
      <aside class="side-nav" aria-label="Practice areas on this page"><p class="mega-h">On this page</p><ul>{side}</ul><a class="btn btn--dark" href="contact.html" style="margin-top:1.5rem;width:100%">Book a consultation</a></aside>
      <div class="practice-list">{blocks}</div>
    </div>
  </div>
</section>
{cta()}
"""

write("practice-areas.html", practice, "Services | Upgrade Law Firm",
      "Trademark registration, patent and copyright services, DRT/DRAT cases, civil cases, High Court practice, property title verification, contracts and corporate legal services.")

# ---------- LAND LEGAL OPINION ----------
DOCS = [
 ("file", "Current Sale Deed / Title Deed", "Latest registered document relating to the property."),
 ("search", "Encumbrance Certificate (EC) from 1975 to date", "Complete EC from 01.01.1975 up to the present date, covering the entire title period."),
 ("files", "Latest Patta &amp; Chitta", "Current / latest Patta and Chitta in the name of the present owner, wherever applicable."),
 ("temple", "No Temple / Religious Institution Certificate", "Certificate confirming that the property does not belong to or fall under any Temple, Religious Institution or Endowment."),
 ("files", "All Mother / Parent Documents", "Complete chain of previous title documents from the root of title up to the present owner’s document, including previous sale deeds, settlement deeds, gift deeds, partition deeds, release deeds, rectification deeds and other related documents."),
 ("map", "FMB Sketch (Field Measurement Book Sketch)", "Latest available FMB sketch relating to the relevant Survey Number / Sub-Division Number."),
 ("file", "UDR A-Register Extract", "Latest UDR A-Register extract relating to the property, Survey Number and Sub-Division."),
 ("grid", "Layout Approval / Layout Status", "Approved Layout Plan and Approval Proceedings, if the property forms part of an approved layout. If the layout is not approved, provide all available documents and details regarding the layout, including any regularisation or planning authority proceedings, if applicable."),
]
docs = "\n".join(f'<label class="doc-card doc-check reveal" for="doc-{n}"><input type="checkbox" id="doc-{n}" data-doc="{t.replace("&amp;", "&")}"><span class="doc-num" aria-hidden="true">{n:02d}</span><div class="icon-box">{I[i]}</div><div><h3><span class="sr-only">{n}. </span>{t}</h3><p>{d}</p><span class="doc-state" aria-hidden="true"><span class="box"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="M20 6 9 17l-5-5"/></svg></span><span class="txt-off">Mark as ready</span><span class="txt-on">Ready</span></span></div></label>' for n, (i, t, d) in enumerate(DOCS, 1))
details = ["District", "Taluk", "Village", "Revenue Village", "Survey Number", "Sub-Division Number", "Patta Number", "Total Extent", "Plot Number (if applicable)", "Four Boundaries", "Name of Present Owner", "Name of Proposed Purchaser (if applicable)", "Any other relevant documents (conversion, regularisation, etc.)"]
dl = "".join(f'<li>{I["check"]}<span>{d}</span></li>' for d in details)
llo = page_hero("Land Legal Opinion", "Hosur, Krishnagiri District", "Documents required for a land legal opinion", "Please provide the following documents for a complete title verification and legal opinion.") + f'''
<section class="section section--alt">
  <div class="container">
    <div class="tracker no-print reveal" id="doc-tracker">
      <div class="tracker-text">
        <strong>Track your documents</strong>
        <span>Tick each document as you collect it. Your progress is saved on this device.</span>
      </div>
      <div class="tracker-meter">
        <div class="meter" role="progressbar" aria-valuemin="0" aria-valuemax="8" aria-valuenow="0" aria-label="Documents ready"><span></span></div>
        <span class="tracker-count"><b data-count>0</b> of 8 ready</span>
      </div>
      <div class="btn-row">
        <button class="btn btn--primary" type="button" data-send-status>{I["wa"]} Send status on WhatsApp</button>
        <button class="btn btn--outline" type="button" data-print>{I["printer"]} Print</button>
        <button class="btn btn--ghost" type="button" data-reset>Reset</button>
      </div>
    </div>
    <div class="doc-grid">{docs}</div>

    <div class="detail-panel reveal">
      <h3><span class="icon-box" style="width:44px;height:44px">{I["list"]}</span>Additional property details to be provided</h3>
      <ul class="check-list">{dl}</ul>
    </div>

    <div class="note-grid">
      <div class="note reveal"><div class="icon-box" style="background:#fff">{I["fileup"]}</div><p><strong>All documents should preferably be latest, complete and legible copies.</strong>The legal opinion will be issued after verification of the title chain, registration records, revenue records, encumbrances, survey particulars, layout status and other relevant property records.</p></div>
      <div class="note note--dark reveal"><div class="icon-box">{I["file"]}</div><p><strong style="color:#fff">PDF or clear scans accepted</strong>Documents may be submitted in PDF format or as clear scanned copies.</p></div>
    </div>

    <div class="btn-row no-print reveal" style="margin-top:2.5rem">
      <a class="btn btn--dark" href="https://wa.me/{WA}?text={'Hello, I would like a land legal opinion. I am sending the documents.'.replace(' ', '%20')}" target="_blank" rel="noopener">{I["wa"]} Send documents on WhatsApp</a>
      {E(f'<a class="btn btn--outline" href="mailto:{EMAIL}?subject=Land%20legal%20opinion%20-%20documents">{I["mail"]} Send by email</a>')}
    </div>
  </div>
</section>
{cta()}
'''
write("land-legal-opinion.html", llo, "Documents Required for Land Legal Opinion | Upgrade Law Firm, Hosur",
      "Checklist of documents required for a land legal opinion and title verification in Hosur, Krishnagiri District: sale deed, EC from 1975, patta, chitta, FMB sketch, UDR extract and more.")

# ---------- CONTACT ----------
opts = "".join(f'<option value="{o}">{o}</option>' for o in SERVICE_OPTIONS)
cityopts = "".join(f'<option>{c}</option>' for c in CITIES) + "<option>Other</option>"
contact = page_hero("Contact", "Contact us", "Book a consultation", "Tell us briefly about your matter and we will get back to you. For urgent matters, please call.") + f'''
<section class="section">
  <div class="container contact-grid">
    <div class="reveal">
      <h2 style="font-size:1.75rem">Get in touch</h2>
      <ul class="contact-list">
        <li><div class="icon-box">{I["phone"]}</div><div><span class="label">Phone</span><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></div></li>
        <li><div class="icon-box">{I["wa"]}</div><div><span class="label">WhatsApp</span><a href="https://wa.me/{WA}" target="_blank" rel="noopener">Chat with us</a></div></li>
        {E(f'<li><div class="icon-box">{I["mail"]}</div><div><span class="label">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>')}
        <li><div class="icon-box">{I["clock"]}</div><div><span class="label">Working hours</span><address>{HOURS}</address></div></li>
        <li><div class="icon-box">{I["pin"]}</div><div><span class="label">Head office</span><address>{ADDRESS}</address></div></li>
      </ul>
      <div class="map-wrap">
        <iframe title="Map of Upgrade Law Firm, Taluk Office Road, Hosur" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=95%2F1%20Taluk%20Office%20Road%2C%20Hosur%20635109%2C%20Tamil%20Nadu&output=embed"></iframe>
      </div>
    </div>
    <div class="form-card reveal">
      <h2 style="font-size:1.5rem">Consultation request</h2>
      <p style="color:var(--color-text-muted)">Fields marked <span style="color:#b42318">*</span> are required.</p>
      <form id="consult-form" novalidate data-whatsapp="{WA}" data-email="{EMAIL}">
        <div class="form-grid">
          <div class="field"><label for="f-name">Full name <span class="req">*</span></label><input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="e-name"><p class="error" id="e-name">Please enter your name.</p></div>
          <div class="field"><label for="f-phone">Phone <span class="req">*</span></label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required aria-describedby="e-phone"><p class="error" id="e-phone">Please enter a valid phone number.</p></div>
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" aria-describedby="e-email"><p class="error" id="e-email">Please enter a valid email address.</p></div>
          <div class="field"><label for="f-city">City</label><select id="f-city" name="city"><option value="">Select…</option>{cityopts}</select></div>
          <div class="field full"><label for="f-service">Area of help <span class="req">*</span></label><select id="f-service" name="service" required aria-describedby="e-service"><option value="">Select a practice area…</option>{opts}</select><p class="error" id="e-service">Please choose an option.</p></div>
          <div class="field full"><label for="f-msg">Brief description <span class="req">*</span></label><textarea id="f-msg" name="message" required aria-describedby="h-msg e-msg"></textarea><p class="hint" id="h-msg">Do not include confidential details here. We will discuss them during the consultation.</p><p class="error" id="e-msg">Please describe your matter briefly.</p></div>
          <div class="full consent"><input type="checkbox" id="f-consent" name="consent" required><label for="f-consent">I understand that sending this request does not create an advocate–client relationship.</label></div>
        </div>
        <div class="form-actions" style="margin-top:1.25rem">
          <button class="btn btn--dark" type="submit">{I["wa"]} Send via WhatsApp</button>
          {E(f'<button class="btn btn--outline" type="button" data-send-email>{I["mail"]} Send via email</button>')}
        </div>
        <p class="form-status" role="status" aria-live="polite" style="margin-top:.75rem"></p>
      </form>
    </div>
  </div>
</section>
{presence_section()}
'''
write("contact.html", contact, "Contact & Book a Consultation | Upgrade Law Firm, Hosur",
      "Contact Upgrade Law Firm, No. 95/1, Taluk Office Road, Hosur 635109. Call or WhatsApp +91 76048 33814 to book a consultation.")

# ---------- CAREERS ----------
JOBS = [
    dict(id="paralegal", title="Paralegal", icon="list", where="Remote or any of our branches",
         summary="Support our advocates with drafting, documentation, filings and follow-up at courts and government offices.",
         resp=["Draft and proofread notices, petitions, affidavits, agreements and applications under an advocate's guidance",
               "Prepare and organise case files, briefs and document checklists",
               "Collect and check property documents such as sale deeds, EC, patta, chitta and FMB sketches for title verification",
               "File papers and follow up at courts, Sub-Registrar offices, Taluk offices and other government offices in your area",
               "Assist with trademark, company, GST and FSSAI filings on government portals",
               "Keep the case diary, hearing dates and client updates current"],
         req=["Law degree (completed or in the final year), a diploma in law or paralegal studies, or a graduate with legal office experience",
              "Good written English and Tamil; Kannada is an advantage",
              "Comfortable with MS Word, Excel and online government portals",
              "Organised, careful with detail and able to keep client information confidential",
              "Able to work remotely or from any of our branches, and visit courts and government offices near you when needed"]),
    dict(id="crm", title="Customer Relationship Manager", icon="users", where="Hosur head office",
         summary="Be the first point of contact for our clients, guide each enquiry to the right advocate and keep clients informed.",
         resp=["Answer calls, WhatsApp messages and website enquiries promptly and professionally",
               "Understand each client's need and route it to the right advocate or team member",
               "Schedule consultations and manage the appointment calendar",
               "Collect documents and information from clients and track what is pending",
               "Give clients regular updates on the status of their matters",
               "Keep client records and enquiry status up to date in the firm's CRM",
               "Follow up on fees, payments and client feedback"],
         req=["Graduate in any discipline",
              "Experience in client service, front office or relationship management is preferred",
              "Clear spoken English and Tamil; Kannada or Hindi is an advantage",
              "Polite, patient and well organised",
              "Comfortable with phones, WhatsApp Business and spreadsheets or CRM tools",
              "Discreet with confidential client information"]),
]
def job_card(j):
    li = lambda xs: "".join(f"<li>{I['check']}<span>{x}</span></li>" for x in xs)
    return f"""<article class="job reveal" id="{j['id']}">
  <div class="job-head">
    <div class="icon-box">{I[j['icon']]}</div>
    <div>
      <h2>{j['title']}</h2>
      <ul class="job-meta"><li>{I['pin']}{j['where']}</li><li>{I['clock']}Full time</li></ul>
    </div>
  </div>
  <p class="job-summary">{j['summary']}</p>
  <div class="job-cols">
    <div><h3>What you'll do</h3><ul class="job-list">{li(j['resp'])}</ul></div>
    <div><h3>What we look for</h3><ul class="job-list">{li(j['req'])}</ul></div>
  </div>
  <a class="btn btn--dark" href="#apply" data-apply="{j['title']}" data-track="career_apply_click">Apply for this role {I['arrow']}</a>
</article>"""
jobopts = "".join(f'<option value="{j["title"]}">{j["title"]}</option>' for j in JOBS)
jump = "".join(f'<a href="#{j["id"]}">{I[j["icon"]]}{j["title"]}</a>' for j in JOBS)
cards = "".join(job_card(j) for j in JOBS)
email_li = E(f'<li><div class="icon-box">{I["mail"]}</div><div><span class="label">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>')
careers_body = page_hero("Careers", "Careers", "Join Upgrade Law Firm", "We are hiring for two roles: a Paralegal (remote or at any of our branches) and a Customer Relationship Manager at our Hosur head office.") + f"""
<section class="section">
  <div class="container">
    <div class="job-jump reveal">{jump}</div>
    <div class="jobs">
      {cards}
    </div>
  </div>
</section>
<section class="section section--alt" id="apply">
  <div class="container apply-grid">
    <div class="reveal">
      <span class="eyebrow">Apply</span>
      <h2>Send your application</h2>
      <p>Fill in the form and WhatsApp opens with your details ready to send. Please attach your resume (PDF) in the same chat.</p>
      <ul class="contact-list">
        <li><div class="icon-box">{I["wa"]}</div><div><span class="label">WhatsApp</span><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{PHONE_DISPLAY}</a></div></li>
        {email_li}
        <li><div class="icon-box">{I["pin"]}</div><div><span class="label">Office</span><address>{ADDRESS}</address></div></li>
      </ul>
    </div>
    <div class="form-card reveal">
      <form id="career-form" novalidate data-whatsapp="{WA}">
        <div class="form-grid">
          <div class="field"><label for="c-name">Full name <span class="req">*</span></label><input id="c-name" name="name" type="text" autocomplete="name" required><p class="error">Please enter your name.</p></div>
          <div class="field"><label for="c-phone">Phone <span class="req">*</span></label><input id="c-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required><p class="error">Please enter a valid phone number.</p></div>
          <div class="field full"><label for="c-role">Position <span class="req">*</span></label><select id="c-role" name="role" required><option value="">Select a position</option>{jobopts}</select><p class="error">Please choose a position.</p></div>
          <div class="field"><label for="c-qual">Qualification <span class="req">*</span></label><input id="c-qual" name="qual" type="text" required><p class="error">Please enter your qualification.</p></div>
          <div class="field"><label for="c-exp">Experience</label><select id="c-exp" name="exp"><option>Fresher</option><option>Less than 1 year</option><option>1 to 3 years</option><option>More than 3 years</option></select></div>
          <div class="field"><label for="c-city">Current city</label><input id="c-city" name="city" type="text" autocomplete="address-level2"></div>
          <div class="field"><label for="c-loc">Preferred location</label><select id="c-loc" name="loc"><option value="">No preference</option><option>Remote</option>{"".join(f"<option>{c}</option>" for c in CITIES)}</select></div>
          <div class="field full"><label for="c-msg">About you</label><textarea id="c-msg" name="message" placeholder="A few lines about your experience and why this role suits you"></textarea></div>
        </div>
        <div class="form-actions" style="margin-top:1.25rem"><button class="btn btn--dark" type="submit">{I["wa"]} Apply via WhatsApp</button></div>
        <p class="form-status" role="status" aria-live="polite" style="margin-top:.75rem"></p>
      </form>
    </div>
  </div>
</section>
"""
write("careers.html", careers_body, "Careers | Upgrade Law Firm, Hosur",
      "Job openings at Upgrade Law Firm, Hosur: Paralegal and Customer Relationship Manager. Read the role details and apply via WhatsApp.")
print("ok")
