# Omas Farms website

A lightweight, responsive static website for Omas Farms and Multi Links Enterprise.

## Pages

- `index.html` — homepage, project summary, planned offerings, operating principles and contact calls to action.
- `about.html` — project background, mission, location and approach.
- `products.html` — planned table eggs and potential by-products, with availability caveats.
- `gallery.html` — honest project journal landing page; no stock photography is presented as farm imagery.
- `contact.html` — supplied phone, WhatsApp and email details.

Shared styling is in `css/site-v2.css`; mobile navigation and the copyright year are handled by `js/site.js`.

## Run locally

Open `index.html` in a browser, or serve this directory with any static file server. There is no build step or backend. WhatsApp opens a prefilled chat and email links open the visitor's email app. A contact form is not shown because no form delivery service has been configured.

## Content accuracy notes

- The supplied pitch material identifies the project as being in development and funding stage. Site copy uses proposed/planned language and does not claim current production or supply.
- Capacity is intentionally omitted because the supplied documents conflict between 5,000 and 10,000 birds.
- The About page links to FasterCapital and describes EquityPilot acceptance and the $50,000 fundraising target using wording supplied by the owner. Retain the agreement or written confirmation supporting the acceptance claim.
- Named staff biographies are omitted because supplied documents contain inconsistent names and roles.
- No actual farm photos, physical visit address, domain, social profiles, or contact-form service were supplied.
- The WhatsApp and email details used here are the contact details supplied in the pitch document. Confirm they are the preferred public contacts before launch.

## Before launch

Replace the custom illustrations with approved farm/team photography and the official logo when available. Confirm public contact details, team roster, farm capacity, product availability, domain, and any financing statement. Configure a real contact form only after choosing a provider and recipient.


## Website security

The six public pages use a Content Security Policy that limits scripts and images to the site, permits the Google Fonts styles and fonts used by the design, and blocks forms, embedded frames, plugins, workers and network connections initiated by scripts. New tab links use `noopener noreferrer`. The pages also set a no-referrer policy.

Run `python3 scripts/check_site_security.py` after editing the pages to check these rules.

GitHub Pages serves the site over HTTPS. Enable **Enforce HTTPS** in the repository's Pages settings where available. HTTP response headers such as `frame-ancestors`, `X-Frame-Options`, `X-Content-Type-Options` and HSTS are controlled by the hosting service. The HTML policy cannot configure those headers. If the site moves to a host that supports custom response headers, configure them there.
