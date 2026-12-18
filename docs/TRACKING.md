# Website action tracking (for the CRM / ERP)

Every action a visitor takes on the site goes through one function in
`assets/js/main.js`:

```js
ULF.track(action, details)
```

You don't need to add anything to the pages. Links are labelled
automatically from what they point to.

## Actions recorded

| action | when it fires | extra fields |
|---|---|---|
| `call_click` | any phone link (top bar, footer, floating button, Call now) | zone |
| `whatsapp_click` | any WhatsApp link | zone |
| `email_click` | any email link (once an email address is set) | zone |
| `book_consultation_click` | any "Book a consultation" / "Talk to us" button | zone |
| `enquire_click` | any "Enquire now" button | zone, **service** |
| `documents_checklist_click` | buttons that open the land legal opinion checklist | zone, service |
| `consultation_submit` | the consultation form is sent | channel, **service**, **lead** (name, phone, email, city, message) |
| `documents_status_send` | the document tracker's "Send status on WhatsApp" | ready, total |
| `team_presentation_open` | "Present team" is opened | — |

Every event also carries `page`, `zone` (header, topbar, hero, footer,
floating-buttons, cta-band, the service id, and so on), `time`, `url`
and `referrer`.

## Connecting a CRM later (pick one)

1. **Webhook / API endpoint.** Add this before `main.js` loads, or at the
   top of it:

   ```html
   <script>window.ULF = { config: { endpoint: "https://your-crm.example/api/website-events" } };</script>
   ```

   Each event is POSTed as JSON (with `sendBeacon`, so it still arrives
   when the visitor leaves for WhatsApp or a call).

2. **Browser event.** Any CRM widget script can listen:

   ```js
   document.addEventListener('ulf:track', e => myCrm.log(e.detail));
   ```

3. **Google Tag Manager / analytics.** Events are pushed to
   `window.dataLayer` as `ulf_<action>`, such as `ulf_enquire_click`.
   For privacy, personal details (the `lead` block) are never sent here.

For routing in the ERP, use `service` (which of the 14 services) to
assign the lead to the right team member. `zone` and `page` show which
part of the site brought the lead in.

Set `ULF.config.debug = true` to print every event in the browser console
while testing.
