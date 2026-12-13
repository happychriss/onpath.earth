# Legal notices: sources and deployment assumptions

Sources initially compiled on 27 October 2026; deployment notes updated on 13 December 2026. These records are not a certification of legal compliance.

## Operator

Confirmed against the operator's existing public privacy notice at https://44-2.de/datenschutz/:

- Christian Neuhaus
- Fabriciusstr. 11–12, 40721 Hilden, Germany
- info@44-2.de (until 30 October 2026; since then info@onpath.earth – Cloudflare Email Routing to the operator's inbox, owner decision)

The existing imprint has ambiguous formatting and a malformed email. The privacy notice supplies the complete address and correctly formed email. No tax ID, register entry, professional status or charity status has been invented.

## Primary sources

- Provider information: https://www.gesetze-im-internet.de/ddg/__5.html
- GDPR information duties and lawful processing: https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679
- Data-subject rights: https://www.edpb.europa.eu/sme/be-compliant/respect-individuals-rights_de
- Hosting provider and retention criteria: https://www.cloudflare.com/privacypolicy/
- Processor terms and international transfers: https://www.cloudflare.com/cloudflare-customer-dpa/
- Dataset-dependent log retention: https://developers.cloudflare.com/observability/logs/
- Competent regional supervisory authority: https://www.ldi.nrw.de/

## Deployment review — 13 December 2026

The website is already served by Cloudflare Pages from this repository's `main` branch. The owner confirmed the production planner and the new app release on 13 December 2026 and authorized search indexing after the final checks.

The bilingual privacy notice was updated against app 0.18.20, the planner and the map server and merged in PR #36. Its production-server wording was prepared for the next Google Play version; the owner has now confirmed the production transition. The notice describes Cloudflare hosting, Email Routing, processing terms, international transfers, storage and request limits. See `legal_content.py` for the maintained text rather than the earlier hosting assumptions in this document.

The website source uses no analytics, advertising, third-party script embeds or remote fonts. The current review covers the website build, its public pages and the source-level descriptions. It does not independently inspect the owner's Cloudflare contracts, account settings, Play Console or a tester's phone.

`legal_review_complete` records completion of the project's publication review using the merged notices and the owner's release instruction; it is not legal certification. The separate `search_indexing_enabled` setting records the indexing decision. Both are enabled for the 13 December 2026 website launch. Cloudflare branch previews remain in review mode. Private hosting or data-processing changes must still be reflected in the notices when they occur.
