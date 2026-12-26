Brazil's central bank raised its interest rate, the Selic, to 15% in June 2025, the highest since 2006. In 2026 it cut the rate five times, to 13.75% by September. This dataset has the Selic since 1999 and the price of a dollar in reais since 1994, for every business day.

## What stands out

- **From 2% to 15% in under five years.** The Selic was at its lowest from August 2020 to March 2021.
- **The central bank's dollar rate peaked at 6.21 reais on 2 January 2025.** Its low for 2026 was 4.90, on 11 May, and it was 5.68 on 24 December.
- **The dollar rose 28% against the real in 2024 and fell 11% in 2025.** In 2026 it was up 3% by 24 December.
- **The rate was 45% in March 1999**, weeks after Brazil let its currency float.

## Data

- `data/daily.csv`: one row per business day, with the dollar rate and the Selic.
- `data/selic-changes.csv`: every change in the Selic, with the day it took effect.

## Caveats

- **The Selic here is the target set at the central bank's meetings.** Rates that people and firms pay are higher.
- **The dollar rate is the PTAX selling rate**, worked out by the central bank each day. Since July 2011 it averages dealers' quotes; before that it averaged actual deals between banks. Prices during the day can go higher, and banks and card firms charge more.
- **Not adjusted for inflation.** Prices in Brazil have risen a lot since 2002, so that year's peak of 3.96 reais was worth far more than the same sum in 2026.
- **The Selic column is blank before 5 March 1999**, when the target began.
- **For prices**, see [Brazil inflation](https://datahub.io/core/brazil-inflation).

## Source and licence

Banco Central do Brasil, [Selic target](https://dadosabertos.bcb.gov.br/dataset/432-taxa-de-juros---meta-selic-definida-pelo-copom) and [US dollar, daily selling rate](https://dadosabertos.bcb.gov.br/dataset/1-taxa-de-cambio---livre---dolar-americano-venda---diario), retrieved 26 December 2026. Open Database License (ODbL): use it freely and credit the central bank. If you publish a database built from it, use the same licence.

## Upkeep

Updated daily, Monday to Friday, by a job that fetches and checks the new values. Figures quoted here and in the chart text are as of 24 December 2026.
