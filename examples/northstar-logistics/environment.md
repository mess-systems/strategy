> **Invented example company; all figures and scenarios are synthetic and illustrative only.**

# Northstar Logistics · External environment

## Stop 2 — Operations selected these four factors on 2026-12-30 after source review

- [Fact] [PostgreSQL row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) normally exempts table owners. Exercise depot isolation with the actual reader role.
- [Fact] [OpenBao database secrets](https://openbao.org/docs/secrets/databases/) can generate credentials from configured roles. Test a short support session before changing every depot.
- [Fact] [Cloudflare cache defaults](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/) exclude HTML and JSON by default. Check overrides on dispatch routes before attributing stale responses to the edge.
- [Fact] [OWASP on indirect prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) identifies untrusted external content as a source of instructions to a model. Include hostile shipment notes in the pilot evaluation.
