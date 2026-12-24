![Furkan Özbek — Financial Systems, Treasury & Derivatives, Test Automation](assets/banner.svg)

I work on financial systems, with a focus on treasury and derivatives. I turn business rules into automated tests and investigate where the results diverge from what a customer sees.

**Email** &middot; [frknozbek54@gmail.com](mailto:frknozbek54@gmail.com)

<p align="center">
<img src="assets/java.svg" alt="Java" title="Java" width="36" height="36"> &nbsp; <img src="assets/typescript.svg" alt="TypeScript" title="TypeScript" width="36" height="36"> &nbsp; <img src="assets/javascript.svg" alt="JavaScript" title="JavaScript" width="36" height="36"> &nbsp; <img src="assets/postgresql.svg" alt="PostgreSQL" title="PostgreSQL" width="36" height="36"> &nbsp; <img src="assets/playwright.svg" alt="Playwright" title="Playwright" width="36" height="36"> &nbsp; <img src="assets/selenium.svg" alt="Selenium" title="Selenium" width="36" height="36"> &nbsp; <img src="assets/react.svg" alt="React" title="React" width="36" height="36"> &nbsp; <img src="assets/spring.svg" alt="Spring" title="Spring" width="36" height="36"> &nbsp; <img src="assets/nextjs.svg" alt="Next.js" title="Next.js" width="36" height="36"> &nbsp; <img src="assets/docker.svg" alt="Docker" title="Docker" width="36" height="36"> &nbsp; <img src="assets/git.svg" alt="Git" title="Git" width="36" height="36"> &nbsp; <img src="assets/githubactions.svg" alt="GitHub Actions" title="GitHub Actions" width="36" height="36"> &nbsp;
</p>

## Did the money move?

In [ParaBank](https://github.com/ritzykey/parabank-playwright), my test transfers $25 from checking to savings in the browser. It checks the confirmation message, then reads both balances through the API. Checking should be down $25 and savings up $25.

What if both accounts are the same? The demo bank accepts the transfer. I documented [the defect](https://github.com/ritzykey/parabank-playwright/blob/main/docs/known-issues.md#ki-15) and wrote a [regression test](https://github.com/ritzykey/parabank-playwright/blob/main/tests/ui/transfers.ui.spec.ts#L30) that expects the bank to reject it.

**45 Playwright tests** · [27 API](https://github.com/ritzykey/parabank-playwright/tree/main/tests/api) · [18 UI](https://github.com/ritzykey/parabank-playwright/tree/main/tests/ui) · [16 defect reports](https://github.com/ritzykey/parabank-playwright/blob/main/docs/known-issues.md)

## Open source

- **Bruno** · [Reproduced a Windows startup issue](https://github.com/usebruno/bruno/issues/10412) and [proposed a fix](https://github.com/usebruno/bruno/pull/10327) for port detection in colored terminal output.

[![16 merged pull requests across 5 external repositories. Primary languages across 18 public non-fork repositories with a detected language — Dart 5, Java 5, Python 3, TypeScript 3, JavaScript 2.](assets/activity.svg)](https://github.com/pulls?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Aritzykey+-user%3Aritzykey)

<sub>GitHub snapshot · 24 Dec 2026 · Repositories without a detected language are excluded from the chart.</sub>

## Beyond banking

- [Turkey District Maps](https://github.com/ritzykey/turkey-district-maps) · A React component for displaying Turkish districts as SVG maps.
- [3D product showcase](https://github.com/ritzykey/cakmak-site) · A scroll-driven product page built with Next.js and React Three Fiber.
