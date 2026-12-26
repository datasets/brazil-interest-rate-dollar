# Provenance

`sgs-432.json.gz` (sha256 c37d4ba4bde23fb9fb4cd6df0352e9b4e58410bd568d040ca308c6c9af388152): Banco Central do Brasil, time series system (SGS), series 432, the Selic target, from https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados. `sgs-1.json.gz` (sha256 ad2bc8ca6ef2d7e1b82cc8d7900e6ad03b487e9a229104ba0a10cf4f5109cb8b): the same system, series 1, US dollar selling rate. Both are fetched ten years at a time, the most the source gives in one request, and joined. Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. They are snapshots; the scheduled job updates `data/` only.

Licence: both series are marked "Open Data Commons Open Database License (ODbL)" on the central bank's open data site (https://dadosabertos.bcb.gov.br/dataset/432-taxa-de-juros---meta-selic-definida-pelo-copom and https://dadosabertos.bcb.gov.br/dataset/1-taxa-de-cambio---livre---dolar-americano-venda---diario). A database made from this one must carry the same licence.

Changes made: dates rewritten as year-month-day, the two series joined on business days, dollar rates before the real began on 1 July 1994 dropped, and a list of rate changes worked out. No value altered.
