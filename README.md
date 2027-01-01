![TrapGuard AI — Security tabletop simulator](docs/banner.svg)

# TrapGuard AI

**[15 ways to contribute](docs/start-here.md)** · [Import errors](https://github.com/yelgoo/TrapGuard/issues/3) · [Restart a drill](https://github.com/yelgoo/TrapGuard/issues/4) · [Setup & tests](CONTRIBUTING.md) · [Open tasks](https://github.com/yelgoo/TrapGuard/contribute)

Try a team decision in one browser. Record A/B/C counts without names, choose an answer, and compare the reasoning in the printable report.

[Try Studio](https://trapguard.pages.dev/studio.html) · [Eigene Übung erstellen](https://trapguard.pages.dev/studio.html?lang=de) · [Authoring guide](docs/studio.md)

[Try three quick drills](https://trapguard.pages.dev/#drills) · [Übungen auf Deutsch](https://trapguard.pages.dev/#drills-de) · [Give feedback](https://github.com/yelgoo/TrapGuard/issues/new?template=drill.yml)

**Pilot invitation:** Pick one case before reading the explanation. Ask a teammate to decide independently. Which clue changed your minds? Share only fictional details. No sign-up is needed to practice. GitHub feedback is public.

**An unexpected payroll file alert just appeared. Was it a person, a preview service, or something else?** Give your team ten minutes to decide what evidence they need and who should take the next step.

[Open the live demo](https://trapguard.pages.dev/) · [Run the first exercise](docs/exercise.md) · [Contribute](CONTRIBUTING.md)

> **Training simulation only.** Every event is fictional. TrapGuard has no live sensors, production backend, AI inference, authentication or billing. Its response suggestions are written in advance.

![Desktop overview with sample alerts, activity and local trap counts](docs/dashboard.png)

## Run a two-person drill

Choose a case below. Send the same link to a teammate and decide separately before comparing your reasoning. The **Copy case link** button shares only the exercise number and language. Answers and notes stay out of the URL.

| English | Deutsch |
| --- | --- |
| [Payroll preview](https://trapguard.pages.dev/#drills-1) | [Gehaltsliste](https://trapguard.pages.dev/#drills-de-1) |
| [Shared link](https://trapguard.pages.dev/#drills-2) | [Geteilter Link](https://trapguard.pages.dev/#drills-de-2) |
| [Backup exception](https://trapguard.pages.dev/#drills-3) | [Backup-Ausnahme](https://trapguard.pages.dev/#drills-de-3) |

## Why rehearse?

A small IT team can agree on an incident policy and still disagree about the first response. A realistic-looking alert gives analysts, managers and managed service providers (MSPs) a concrete decision to discuss without accessing a customer environment.

### Try it in a minute

1. Open the [demo](https://trapguard.pages.dev/) and select **Documents** under the introduction.
2. Select a severity and click **Simulate access**. Read the timestamp and source. Before looking at the suggestion, write down two possible explanations.
3. Choose an owner and an evidence request. Mark the alert resolved, then reopen it under **Alerts** if new information changes the decision.

## What you can practice

| Scenario | Question for the team |
| --- | --- |
| Document opened | Could preview generation explain a payroll file access? |
| Database queried | Which scheduled job could account for the query? |
| Link visited | Could an email scanner have followed the URL? |
| Folder accessed | Which sync or permission change would you review? |

Create fictional traps, pause and resume them, compare activity intervals, filter records and revisit resolved alerts. Reset the examples from demo settings. The landing page includes a responsive particle sphere and interactive canvas sculptures.

<details>
<summary>Desktop and mobile screenshots</summary>

![Landing page](docs/landing.png)
![Simulated alert with suggested response](docs/alert.png)

<img alt="Mobile landing page" src="docs/mobile.png" width="30%"> <img alt="Mobile dashboard" src="docs/mobile-dashboard.png" width="30%"> <img alt="Mobile alert details" src="docs/mobile-alert.png" width="30%">
</details>

## Architecture

A single static document contains the interface, sample records, interaction logic, inline SVG, Canvas 2D animations and embedded Geist font. No bundler, framework, external font server or API key is required.

| Component | Responsibility |
| --- | --- |
| HTML and CSS | Responsive layout, forms, dialog and navigation |
| Vanilla JavaScript | Seed examples, apply state changes, aggregate statistics and select guidance by trap type |
| Canvas and SVG | Particle animation, illustrations and charts |
| Browser storage | Save simulated traps and events under `trapguard-demo-v1`, with in-memory fallback when storage is unavailable |
| Cloudflare Pages | Serve the static document and apply the deployment headers in `_headers` |

## Run locally

With Git and Python 3 installed, run the following in a terminal.

```sh
git clone https://github.com/yelgoo/TrapGuard.git
cd TrapGuard
python -m http.server 8000 --bind 127.0.0.1
```

Open [localhost:8000](http://127.0.0.1:8000/). Use a consistent origin to retain local demo data. The Python server does not apply Cloudflare headers.

### Browser tests

Run `python browser_test.py` with Playwright and Chromium for Studio import, export, PDF and layout checks.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

The test uses fresh Chromium contexts at 1440 × 900 and 390 × 844. It checks canvas changes, layout width, dashboard navigation, trap creation, pause and resume, severity selection, resolution, persistence, reopening and reset. Run `python test.py --capture` to refresh the six screenshots. Pass `--url http://127.0.0.1:8000/` to test the served version.

## Deploy on Cloudflare Pages

For an authorized deployment, make a clean folder containing only `index.html`, `studio.html` and `_headers` at its root. In Workers & Pages, use [Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/) with that folder or its ZIP. No build command or environment variables are needed. Check the preview and verify the [response headers](https://developers.cloudflare.com/pages/how-to/add-custom-http-headers/) before promoting it. Publishing to GitHub alone does not update a Direct Upload project.

## Privacy and security boundaries

- Use invented names only. Do not enter credentials, real customer identifiers, private links or incident data.
- Browser storage is local to the origin and browser profile. It is not encrypted by the app. People sharing the profile may see prior exercises.
- The demo does not transmit exercise records. The hosting provider still receives ordinary web requests when you load the site.
- Reset replaces examples in this browser. Clear site data to remove the saved workspace. There is no cross-device sync or audit trail.
- A simulated event cannot detect, contain or confirm an incident. Follow your organization's approved process for real alerts.

## Practice an incident handoff

Open an alert and expand **Exercise handoff**. Write down what you observed, two plausible explanations, the evidence you need, an owner with a deadline, and a decision with a reopening condition. Each nonblank field counts once. A score of 5/5 means all fields contain text. A facilitator still needs to check the reasoning.

Notes save separately for each alert in this browser. Download a plain text report before leaving a shared device, then reset the example data. Resetting the demo does not remove downloaded reports. Use fictional details only.

For a first team session, use the [ten-minute exercise](docs/exercise.md) and [pilot feedback sheet](docs/pilot.md).

## Roadmap

Proposals for evaluation, with no release commitments.

- [ ] Compare written handoffs against a facilitator rubric.
- [ ] Test scenario packs with MSP service desks.
- [x] Export a single exercise handoff locally as plain text.
- [ ] Provide accessible alternatives to charts.

## FAQ

**Do I need an account?** No. Open the demo and select a scenario.

**Does a trap create a real file or tracked link?** No. It creates a record in the local simulation.

**Is this an AI assistant?** No. The project name includes AI, but the current demo uses fixed guidance.

**Can two people share a session?** There is no shared session. Use one facilitator's screen or compare written decisions separately.

## Contributing and rights

See [the contribution guide](CONTRIBUTING.md). Please use fictional examples in all reports. TrapGuard is available under the [MIT License](LICENSE). The bundled Geist font is covered by its separate SIL Open Font License 1.1 notice embedded in `index.html`.

## Maintainer checks

Run python test.py before publishing. The suite also checks all three drills in English and German at both viewport sizes. [Workflow template](docs/browser-checks.yml) is available for maintainers with workflow permission. Copy it to .github/workflows/checks.yml to enable GitHub Actions.
