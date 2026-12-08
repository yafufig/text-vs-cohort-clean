# Russian strings in frozen code and registered results

All documents, model prompts, training data, charts and the paper are in English. Some verdict labels, check names and notes inside the analysis code and its JSON output are in Russian. They are left unchanged on purpose: the predictions manifests record SHA-256 digests of these files, and translating them would break the evidence that the code was not edited after unsealing. `manuscript/make_s5.py` translates them for Section 5 of the paper.

`originals-ru/` holds the Russian originals of the translated documents. Where a translation and an original differ, the original is the registered text. `adapter-identity-confirmation.md` also stays in Russian because its digest is frozen; its translation is `adapter-identity-confirmation.en.md`.

| Russian | English |
|---|---|
| подтверждена | confirmed |
| опровергнута | refuted |
| недостаточная точность | insufficient precision |
| не различено | not distinguished |
| не проверено | not tested |
| не проверена | not tested |
| срок | deadline |
| описательно | descriptive |
| есть | present |
| есть (производная) | present (derived) |
| отказ | failed |
| да / нет | yes / no |
| опис. | descriptive |
| нет данных | no data |
| огибающая | envelope |
| подвыборка | subsample |
| обучающие | training people |
| тестовые | test people |
| история | history |
| цензурировано снизу / сверху | censored below / above |
| журнал | log |
| самопроверка | self-check |
| допуск | gate |
| печать | seal |
| резерв | reserve |
| манифест прогнозов | predictions manifest |
