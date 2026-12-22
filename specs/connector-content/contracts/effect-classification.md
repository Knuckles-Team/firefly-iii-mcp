# Seam: the effects gate judges by verb

Provider: pipelines PIPE-GATES-R135
Consumer: firefly-iii-mcp CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R019

## Wire shape

The gate reads the served hints and the resolved HTTP verb of each tool. A GET with no destructive declaration is a read, whatever words its name holds.

## Refusal codes

`WRITE_NOT_SERVED_DESTRUCTIVE` and `READ_NOT_SERVED_READONLY` of the gate.

## Authoritative types

`pipelines_hooks/connector/effects.py` of the pipelines repository.

## Test vectors

`tests/test_served_effects.py::test_the_three_named_reads_are_served_read_only` (planned).
