# Источники · 01.01.2027

Целевой поиск, не систематический метаанализ. arXiv, OpenAlex, GitHub, публикации лабораторий,
документация инструментов. Запросы: “coding agents” + “modularity” / “repository structure” /
“maintainability”, “programming language” + “for LLMs” / “token efficiency”, “AGENTS.md”.
Отбор: измеримое сравнение, интересное представление программы либо переносимый метод.
Для статей без пометки о таблице или разделе использованы аннотации; arXiv не гарантия рецензирования.
Для проектов — README, не собственное воспроизведение. Числа ниже принадлежат авторам.

## Данные и методики

- **S01** [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988), постановка и §5.
  SWE-bench Lite и CTXBench, Python. В среднем стоимость вывода выросла более чем на 20%,
  общего улучшения решения задач не обнаружено. Не тест Java и не запрет обязательных инструкций.
- **S02** [Repository Intelligence Graph](https://arxiv.org/abs/2601.10112).
  3 агента, 8 репозиториев, по 30 вопросов. Авторы сообщают среднее снижение времени на 53,9%.
  Карта в основном про сборку; отвечать на вопросы не равно исправлять ошибки.
- **S03** [FeatureLoop](https://arxiv.org/abs/2610.35488), описание набора и рис. 4.
  61 задача, 34 репозитория, меняющиеся требования и накопительные проверки. В пяти языках Java нет.
- **S04** [The Best Programming Language for Tokenmaxxing](https://arxiv.org/abs/2607.22807),
  табл. 2 и §4.2.2. Пять моделей, четыре языка, зависимость расхода выходных токенов Java относительно
  Python от модели. Повторный запуск промежуточных решений показывает лишнюю работу после успеха.
- **S05** [GramTrans](https://arxiv.org/abs/2510.02887), табл. 4. Java HumanEval-X, иное
  представление грамматики, малые обучаемые модели. Не измерение стоимости работы агента в репозитории.
- **S06** [Token Sugar](https://arxiv.org/abs/2512.08266). 799 обратимых сокращений, до 15,1%
  экономии на исходнике, до 11,2% при генерации с обучением. [ShortCoder](https://arxiv.org/abs/2601.09703)
  — родственное направление для Python с дообучением. Не готовые словари под наши модели.
- **S07** [SWE-agent](https://arxiv.org/abs/2405.15793) — интерфейс агент–компьютер как
  переменная опыта. [Multi-SWE-bench](https://arxiv.org/abs/2504.02605) — 1632 задачи
  на семи языках суммарно, включая Java; кандидат для внешней проверки.
- **S08** [Microsoft RepoCoder](https://arxiv.org/abs/2303.12570) — итеративный поиск контекста при
  дополнении кода. [LLM Agents Can See Code Repositories](https://arxiv.org/abs/2606.14061) —
  графы как дополнение к тексту, не замена. [An Empirical Study of Harness Design](https://arxiv.org/abs/2609.20804)
  — эффект инструментов и управления контекстом зависит от модели и бюджета.
- **S09** [Same Stale Fact, Different Carrier](https://arxiv.org/abs/2612.33355) — ложный факт в разных
  местах контекста, позиции и авторитет источника не разделены.
  [Does the Agent’s Map Match the Territory?](https://arxiv.org/abs/2611.29916) — заявленные границы
  зависимостей могут расходиться с фактом уже в день записи.

## Языки для моделей · ссылки на ревизии

- **S10** [aallan/vera](https://github.com/aallan/vera/tree/a9ba8c2423cb1a2eb948c7935723ce36e0ac62df) — адресация по типу и позиции, контракты, эффекты, Wasm.
  [aallan/vera-bench](https://github.com/aallan/vera-bench/tree/c33fe27d49ce15fa71db324347dbbde348c53c7c) — собственный сравнительный стенд, см. Results и оговорки к оценке.
- **S11** [jasisz/aver](https://github.com/jasisz/aver/tree/b94d90e68dbd19610a852ce8afc8539e8f78b089) — verify, запись и повтор эффектов; [sunholo-data/ailang](https://github.com/sunholo-data/ailang/tree/cdcab9fbb44edc5e1fb32f2e092f744ad293d787) — явные эффекты,
  встроенные тесты, контракты и диагностика.
- **S12** [wavect/semaprax](https://github.com/wavect/semaprax/tree/280c7a62baf8010be5839a6f59513db2ba3dd5c2) — семантический граф и привязка изменения к ревизии.
- **S13** [TakatoHonda/sui-lang](https://github.com/TakatoHonda/sui-lang/tree/897faf334e3ec9e275d90db83cf80aff649cc89e) — новая линия Isu, канонический IIR, адресные правки;
  генераторы целевых языков заявлены как планы. [nurl-lang/nurl](https://github.com/nurl-lang/nurl/tree/d88b49563fe2c38aba4555de1e1949fa0bebc832) — префиксные операторы фиксированной арности.

## Инженерный опыт, не контролируемое сравнение стилей

- **S14** Anthropic: [effective-context-engineering-for-ai-agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), [building-effective-agents](https://www.anthropic.com/research/building-effective-agents), [code-execution-with-mcp](https://www.anthropic.com/research/code-execution-with-mcp). Выборка по требованию, дизайн инструментов, локальная обработка результатов.
- **S15** Anthropic: [building-c-compiler](https://www.anthropic.com/research/building-c-compiler), [migrating-api-to-rust](https://www.anthropic.com/research/migrating-api-to-rust). Независимый эталон, сравнение старого и нового пути с воспроизведением входов.
- **S16** Anthropic: [effective-harnesses-for-long-running-agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents), [components-of-agent-memory](https://www.anthropic.com/research/components-of-agent-memory), [demystifying-evals-for-ai-agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), [infrastructure-noise](https://www.anthropic.com/research/infrastructure-noise). Память, проверяемый прогресс, повторы и ресурсы среды.
- **S17** [OpenAI Harness engineering](https://openai.com/index/harness-engineering/) — короткое оглавление и проверяемые границы;
  [Aider repo map](https://aider.chat/docs/repomap.html) — готовое ранжирование по связям и бюджету.
- **S18** [Google DeepMind AlphaDev](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms/) —
  поиск на уровне инструкций. Не свидетельство выигрыша на HotSpot.

## Инструменты и спецификации

- **S19** JDK 25: [Trees](https://docs.oracle.com/en/java/javase/25/docs/api/jdk.compiler/com/sun/source/util/Trees.html),
  [HotSpot](https://docs.oracle.com/en/java/javase/25/vm/java-hotspot-virtual-machine-performance-enhancements.html),
  [java, PrintInlining](https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html),
  [javap](https://docs.oracle.com/en/java/javase/25/docs/specs/man/javap.html), [jfr](https://docs.oracle.com/en/java/javase/25/docs/specs/man/jfr.html).
- **S20** [OpenJDK JMH](https://github.com/openjdk/jmh), [пример профилирования](https://github.com/openjdk/jmh/blob/master/jmh-samples/src/main/java/org/openjdk/jmh/samples/JMHSample_35_Profilers.java),
  [async-profiler](https://github.com/async-profiler/async-profiler). Возможности, не утверждение о наличии или доступе к счётчикам на стенде.
