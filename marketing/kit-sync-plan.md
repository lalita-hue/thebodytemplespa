# GHL → Kit sync plan (Dec 21, 2026)

## Where things stand

| | Count |
|---|---|
| GHL contacts | 9,510 |
| GHL contacts with an email | 7,789 |
| Kit subscribers | 6,580 (5,653 active, 479 bounced, 435 unsubscribed, 13 spam complaints) |
| GHL contacts already in Kit | 6,520 |
| **GHL contacts missing from Kit that can be added** | **1,136** |
| Missing, but unsubscribed / bounced / spam / do-not-disturb in GHL (do NOT add) | 133 |
| GHL contacts with no email (text only) | 1,721 |
| In Kit but not in GHL | 66 |

**The sync stopped in August 2026.** Almost all of the 1,136 missing contacts were added to GHL from August on:
Aug 203, Sep 227, Oct 193, Nov 291, Dec 199. Older contacts are already in Kit.

## Missing contacts by group (each person counted once)

| Group | Missing |
|---|---|
| Spa clients / booked (bookings, intake forms, payment links, feedback form) | 373 |
| Acne / Gut-Skin webinar sign-ups (84 attended, 123 did not) | 207 |
| Other / untagged (mostly phone-call contacts, no form or tag) | 202 |
| Website / Google listing leads | 187 |
| Esthetics / body contouring leads (facials, waxing, lashes, PMU, contouring) | 75 |
| Anxiety & depression treatment plan leads | 47 |
| Google Ads leads (not already in a group above) | 33 |
| Lymphatic, gift cards, Feminine Gut, warm-up list | 12 |

## Other things found in Kit

- **Welcome Sequence** (5 emails) has only 191 people, so most of the list never got a welcome.
- **The two webinar follow-up sequences** ("Wojo Ance-Gut Webinar Attented" and "... Did Not Attented",
  12 emails each) have **0 subscribers**. The webinar follow-up has never run in Kit.
- Only 20 of the 272 webinar sign-ups are in Kit.
- Service tags in Kit are thin (massage therapy 58, esthetics 48, body sculpting 24), so you can't email
  people by service yet, even though GHL knows it.

## Proposed plan

1. **Add the 1,136 missing contacts to Kit.** Tag every one "Imported from GHL – Dec 2026" plus a group tag:
   spa client, webinar attended / webinar not attended, Google listing lead, esthetics, lymphatic, anxiety &
   depression, Google Ads lead. Skip the 133 opted-out or bounced contacts.
2. **Start the right sequence for each group:**
   - Webinar, attended (84) → "Wojo Ance-Gut Webinar Attented"
   - Webinar, did not attend (123) → "Wojo Ance-Gut Webinar Did Not Attented"
   - Spa clients, Google listing, Google Ads, esthetics and anxiety leads → Welcome Sequence
   - Other / untagged (202) → review first (some may be vendors or wrong numbers), then Welcome Sequence
3. **Add service tags to everyone already in Kit**, using GHL tags and forms (massage, lymphatic, esthetics,
   body contouring, webinar, cacao, anxiety plan, gift card buyer, past client). Then you can send each
   service its own campaigns.
4. **Stop the gap from coming back:** each day, during the lead tracker update, Claude adds that day's new
   GHL contacts to Kit with the right tags and sequence. Alternatively, Frank builds a GHL workflow that
   sends new contacts to Kit.
5. **Campaign ideas after the import:**
   - Past spa clients who haven't booked in 60+ days → rebooking offer
   - Google listing and Ads leads who never booked → first-visit special
   - Webinar sign-ups → Acne & Skin Program

Nothing gets added to Kit and no sequence starts until Lalita approves, because sequences send emails.

## Done (Dec 21, 2026)

- All 1,136 missing contacts imported to Kit with group and service tags (133 opted-out/bounced left out).
- Lalita's rule: Welcome Sequence only for spa-service leads who did NOT book (website/Google listing, esthetics,
  anxiety & depression, Google Ads, lymphatic, gift cards). Not for booked clients, webinar (acne) or Feminine Gut leads.
  322 such people added to the Welcome Sequence.
- Of those 322: 193 named no service (home page / general form), 63 esthetics, 46 anxiety & depression, 17 massage,
  2 body contouring, 1 gift card.

## Next: one nurture sequence per service (Lalita's idea)

After the Welcome Sequence, move each not-booked lead into a sequence for the problem they came with:
massage (stress & pain), lymphatic, esthetics (facials / waxing / lashes / PMU), body contouring,
anxiety & depression plan. Webinar sign-ups use the two existing webinar sequences.

## Re-sync Dec 31, 2026 (before the "Review of the Month" blast; Lalita OK)

- GHL 9,738 contacts (7,973 with email) vs Kit 7,787 subscribers: 252 missing (130 added to GHL in December).
- Added 113 new to Kit ("Imported from GHL – Dec 2026" + service tag, or "GHL: Untagged contact" when no service is known).
  Left out: 45 email DND, 94 tagged spam / unsubscribed / bounced / staff, 1 test contact.
- Service tags added to ~950 existing subscribers. Service = what they BOOKED (GHL /contacts/{id}/appointments titles) + GHL service
  tags + form/source. New tags: "treatment plans", "lash & brow". Totals after: massage therapy ~1,055, lymphatic drainage ~312,
  treatment plans ~248, esthetics ~129, waxing ~47, body sculpting ~37, permanent makeup ~26, lash & brow ~22.
- Kit subscribers already unsubscribed/bounced/complained (~950) were left as they are.
- Caution: most "treatment plans" tags come from the anxiety form, which also sits on the couples/Swedish/services pages.
- No Kit automations were ON (checked first), so tagging sent nothing. Scripts: scratchpad kit/ (plan.py, run_import.py).
