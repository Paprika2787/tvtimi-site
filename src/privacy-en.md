# TvTimi privacy policy

Version of {version}. If the translations differ, the [French version](/confidentialite) prevails.

TvTimi is a free mobile app to keep track of the TV series and anime you watch. This page explains which data the app uses, why, for how long, and how to exercise your rights.

## Who is responsible for your data

P.Dev, who publishes TvTimi on a non-professional basis (see the [legal notice](/en/legal-notice)). For any question or request about your data: contact@tvtimi.fr.

## The data TvTimi uses

Your account: your email address, your password (Supabase only keeps a hash of it, from which it cannot be recovered), the app language when you signed up, and your first name if you choose to add it.

Your sign-in: for each open session, Supabase keeps the IP address and the device type that opened it. It also keeps a log of sign-ins (sign-up, sign-in, new password) with the same information.

Your tracking: the shows in your library and their status, the episodes marked as watched, your ratings per episode and per show.

Your agreement to the terms: the version of the terms of use and of this policy that you accepted, with the date.

Technical logs: when an error occurs in the app, a short technical message is recorded with your account identifier, to understand and fix the problem. It contains neither your email nor your password.

Usage counters: to prevent abuse, the server counts the searches, additions, exports and deletion requests made with your account.

Your searches: the text you type in the search is sent to TMDB by TvTimi's servers, without your identity. The results are kept in a cache for 36 hours at most, with no link to your account.

Posters: your phone downloads them from image.tmdb.org, TMDB's image site, which then receives the IP address of your phone.

Crash reports: if you agreed, in your phone's settings, to share analytics data with developers, Apple or Google may send us crash reports for TvTimi. They contain neither your email nor your account identifier, and fall under the privacy rules of Apple or Google.

TvTimi does not collect your location, your contacts or your photos. There is no advertising, no audience measurement and no advertising tracker.

## What stays on your phone

- A copy of your library, your tracking and the changes not yet sent, in a local database, so that the app works offline. It is erased when you sign out.
- Your session and a temporary code used to confirm your email or to choose a new password (PKCE), in the system's secure storage (Keychain on iPhone, encrypted storage on Android). Your session is erased when you sign out.
- The posters already shown, in the app's image cache, which the system may empty.
- Your display preferences, such as the sorting of your library, in the local database. They stay after you sign out.
- The last export of your data, in a temporary folder of the app. It is replaced at the next export, and the system may empty it.

## Why, and on what basis

Creating and running your account, keeping your library and your tracking across devices, sending you the confirmation and new password emails, searching and showing the catalog: this is necessary for the service you ask for when you create an account (performance of a contract).

Keeping proof of your agreement to the terms: our legitimate interest in being able to show what you accepted.

Sessions and the log of sign-ins, technical logs, usage counters and crash reports: our legitimate interest in keeping the app working, secure and protected from abuse.

## For how long

Your account, tracking and agreement data are kept as long as your account exists. When your account is deleted, they are erased immediately from the database; a copy in a backup disappears within 30 days.

Technical logs are erased automatically after 90 days, and with your account if it is deleted before. Usage counters are erased within two days. A session is erased when you sign out or when your account is deleted.

Supabase's log of sign-ins is kept for 28 days at most, and the emails Resend sent you for 30 days.

## Who has access

Nobody but you sees your library or your ratings. We do not sell or rent any data.

These services receive data to run TvTimi:

| Service | Data received | Location | Contract | Transfer outside the European Union |
|---|---|---|---|---|
| Supabase (Supabase Pte. Ltd., Singapore): hosts the accounts and the data | account, sign-in, tracking and agreement data, technical logs and counters | Ireland (European Union), eu-west-1 region | Supabase's data processing addendum (version of August 1, 2026), part of its terms | standard contractual clauses of the European Commission, provided for by that addendum |
| Resend (Plus Five Five, Inc.): sends the confirmation and new password emails | your email address and the content of these emails | sent from Ireland (eu-west-1 region); the data may be kept outside the European Union | Resend's data processing addendum (version of December 31, 2025), part of its terms | standard contractual clauses of the European Commission and EU-U.S. Data Privacy Framework, provided for by that addendum |
| TMDB (TiVo Platform Technologies LLC, Xperi group): provides the catalog and the posters | the text of your searches, from our servers and without your identity; the IP address of your phone when it downloads a poster | servers in several countries, including the United States ([TMDB's privacy policy](https://www.themoviedb.org/privacy-policy)) | TMDB API terms of use (version of October 20, 2023) | EU-U.S. Data Privacy Framework: [certification of Xperi Inc.](https://www.dataprivacyframework.gov/participant/5433), which covers TiVo Platform Technologies LLC |
| GitHub (GitHub, Inc.): publishes the tvtimi.fr site, including this page | the IP address of the device that opens a page of the site | United States | none: GitHub is responsible for it ([its privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)) | EU-U.S. Data Privacy Framework and standard contractual clauses of the European Commission |

Supabase and Resend are our processors: they process this data only on our instructions. TMDB and GitHub process the IP address on their own behalf, under their privacy policy.

## Your rights

At any time, you can:

- view and download your data: Profile, Export my data (a JSON file);
- correct your first name: Profile, Edit my profile;
- delete your account and all your data: Profile, Delete my account;
- ask for access, rectification, erasure or restriction, or object to a processing, by writing to contact@tvtimi.fr. We answer within one month.

The export does not contain the technical logs: they are internal error messages, erased after 90 days.

If you believe your rights are not respected, you can lodge a complaint with the CNIL (cnil.fr), the French data protection authority, or with the authority of the country where you live.

## Security

Exchanges between the app and the servers are encrypted. Each account can only access its own data, a rule enforced by the database itself.

## Minimum age

TvTimi is reserved for people aged 15 and over.

## Changes

If this policy changes, its version and date change at the top of this page. For a significant change, the app tells you before it applies.

## Contact

contact@tvtimi.fr
