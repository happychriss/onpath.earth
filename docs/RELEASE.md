# Before public launch

- [ ] Owner reviews and merges the pull request for the legal pages (see `AGENTS.md`). Only this repository is connected to Pages.
- [ ] Operator address/email and bilingual notices are included; verify they remain current. Review the actual hosting, retention and app data flows; do not publish legal draft text.
- [ ] After legal completion, set `legal_review_complete: true`. Keep `search_indexing_enabled: false` until the owner approves indexing. Neither value certifies facts by itself.
- [ ] Run `python3 scripts/check_release_modes.py`, `python3 build.py --review`, `python3 scripts/check_site.py` and `node --check assets/app.js` on the final integrated source.
- [ ] Add confirmed Google Play test links and real screenshots where appropriate. Do not invent a registration form or an installation invitation.
- [ ] Verify feature status against the current Android release and browser planner before updating any availability claim.
- [ ] Check both languages at desktop/mobile sizes, the language switch, help search and keyboard navigation.
- [ ] Confirm photograph/font/brand notices, final domain and any owner-approved redirects from old public URLs.
- [ ] Keep WordPress drafts unpublished. Private marketing files stay in `happychriss/onpath.private`, never here.

This list is the launch check; pushes to `main` are not evidence that these tasks are done.

## Final indexing switch

After the checks and the owner's launch approval, change `search_indexing_enabled` to true. The existing Cloudflare build command `python3 build.py` then removes the HTML and HTTP noindex rules, allows crawling and creates `/sitemap.xml`. Error pages remain noindex and are excluded from the sitemap. Setting the switch while legal review is incomplete fails the build.

Check the deployed homepage and a help page in both languages, actual response headers, `/robots.txt`, `/sitemap.xml`, and the HTTP status for a genuinely missing URL. Hosting redirects or Cloudflare rules may add headers that the source cannot remove. Submit the sitemap in Google Search Console and Bing Webmaster Tools when access is available; indexing and ranking are not guaranteed. Cloudflare branch builds with `CF_PAGES_BRANCH` other than `main` force review mode, even with `--release`. Other preview hosts must use `--review` or their own indexing controls. Confirm that the actual production branch is still `main`.

To suspend indexing again, set `search_indexing_enabled` to false and deploy. This restores review rules and removes the sitemap from build output; search engines may take time to update their index.

References: [Google indexing requirements](https://developers.google.com/search/docs/essentials/technical), [sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), [canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [Google Play test participation](https://support.google.com/googleplay/android-developer/answer/14151465).

## Website launch — 13 December 2026

The owner authorized indexing after confirming the new app release and the production planner. The integrated source includes privacy PR #36 and the credits/keyword corrections in #35/#37; the architecture page in #39 remains separate. The two publication settings are enabled. The approved two-step tester flow, English screenshot and inline Play fallback are retained; the Google Play closed-test status is unchanged.

Source checks cover the release build, all internal routes and language links, canonical/sharing metadata, sitemap contents and the review-mode safeguards. Deployment verification follows the merge: check the custom domain, not a `pages.dev` preview. Search Console submission requires the owner's existing property access and is not implied by allowing crawling.
