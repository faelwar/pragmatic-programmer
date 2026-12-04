---
type: llm
focus: last_message
weight: 1
---

The report flags that the VIP discount rate can be changed (e.g. 0.1 to another value, or the arithmetic mutated) without any test failing, because test_vip_pays_less only asserts the result is lower
