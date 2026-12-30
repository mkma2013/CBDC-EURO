# CBDC-EURO — Independent Research

This repository is an independent, unofficial open-source research and
software project exploring the digital euro as a proposed central bank digital
currency (CBDC). It is not part of, affiliated with, endorsed by, or acting on
behalf of the European Central Bank (ECB), the Eurosystem, the European Union,
or the official digital euro project. This repository's name does not indicate
official status or a connection to any currency issuer.

**Nothing here issues or represents digital euros.** This repository currently
contains no wallet, payment, custody, settlement, banking, or compliance
functionality. It is not production-ready and must not be used to handle money
or personal financial data.

## Project goals and scope

The project's proposed goals are to:

- study and clearly summarize public ECB and EU digital-euro materials;
- explore design questions around privacy, offline use, holding limits, and
  intermediaries; and
- where useful and agreed, create educational, non-production research
  software that makes design trade-offs easier to discuss.

This project does **not** aim to issue currency, provide a real digital-euro
wallet or payment service, hold or transfer funds, connect to ECB/Eurosystem
systems, or represent official policy. Any prototype would be a research
demonstrator only; no such functionality is currently present.

## Official digital-euro status

The following is a summary of official ECB information checked on **26
December 2026**; it describes the separate ECB/Eurosystem project, not this
repository:

- The ECB reports that a political agreement on the digital-euro Regulation
  was reached in December 2026. The ECB's Governing Council can decide on an
  envisaged issuance date after the Regulation enters into force. This does
  not mean that issuance has been decided.
- The Eurosystem is preparing a 12-month pilot, planned to start in the second
  half of 2027, to test a beta system in real-life situations. A pilot is not
  general public availability.
- The ECB describes the digital euro as intended to complement cash and
  existing payment options, with online and offline use. Its current
  description envisages distribution through banks or public intermediaries.

See the official sources linked below for current details. Legislative and
project status can change; consult the source pages rather than treating this
summary as legal advice or a statement of ECB policy by this project.

## Open design questions for this project

These are research topics, not decisions, implementation claims, or official
policy positions:

- **Privacy:** What privacy properties should be compared for online and
  offline use? What data might intermediaries need to process under applicable
  law, and what should users be able to understand and control?
- **Offline payments:** What should an educational design consider about
  accessibility, device loss, payment limits, and safely reconciling use when
  devices reconnect?
- **Holding limits:** What trade-offs should be explained between a wallet
  holding limit, everyday usability, and financial stability? The ECB describes
  a holding limit and linking a wallet to a bank account for payments above
  that limit; this project has chosen no amount or policy.
- **Role of banks and public intermediaries:** What roles, responsibilities,
  user protections, and access needs should be considered when services are
  distributed through intermediaries?

## Draft roadmap

This is a provisional research outline, not a delivery commitment or release
schedule:

1. Establish project scope and maintain a dated index of official source
   materials.
2. Publish plain-language comparisons of design options and unresolved
   questions, with citations and explicit limitations.
3. If the project agrees on a useful scope, consider a non-production
   demonstrator using simulated balances only; document its assumptions and
   risks before implementation.
4. Review the materials with contributors and revise them as official
   information and project scope change.

There are no project-specific installation, build, or test instructions yet.
No release or real-money use is established. Please read
[CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes and follow the
[Code of Conduct](CODE_OF_CONDUCT.md).

## Official sources

- [ECB: Digital euro overview](https://www.ecb.europa.eu/euro/digital_euro/html/index.en.html)
- [ECB: How would it work?](https://www.ecb.europa.eu/euro/digital_euro/how-it-works/html/index.en.html)
- [ECB: Privacy](https://www.ecb.europa.eu/euro/digital_euro/features/privacy/html/index.en.html)
- [ECB: Digital euro pilot](https://www.ecb.europa.eu/euro/digital_euro/pilot/html/index.en.html)

For private vulnerability reporting, see [SECURITY.md](SECURITY.md).

## License

This project is distributed under the MIT License; see [LICENSE](LICENSE).
