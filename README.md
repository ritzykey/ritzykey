# Furkan Özbek

I work on financial systems, with a focus on treasury and derivatives. I turn business rules into automated tests and investigate where the results diverge from what a customer sees.

## Did the money move?

In [ParaBank](https://github.com/ritzykey/parabank-playwright), my test transfers $25 from checking to savings in the browser. It checks the confirmation message, then reads both balances through the API. Checking should be down $25 and savings up $25.

What if both accounts are the same? The demo bank accepts the transfer. I documented [the defect](https://github.com/ritzykey/parabank-playwright/blob/main/docs/known-issues.md#ki-15) and wrote a [regression test](https://github.com/ritzykey/parabank-playwright/blob/main/tests/ui/transfers.ui.spec.ts#L30) that expects the bank to reject it.

[Explore the 45 Playwright tests](https://github.com/ritzykey/parabank-playwright/tree/main/tests) · [Read the 16 defect reports](https://github.com/ritzykey/parabank-playwright/blob/main/docs/known-issues.md)

## Open source

- **Bruno** · [Reproduced a Windows startup issue](https://github.com/usebruno/bruno/issues/10412) and [proposed a fix](https://github.com/usebruno/bruno/pull/10327) for port detection in colored terminal output.
