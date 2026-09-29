# Governance records

Append-only audit records of governance decisions (approval-rules.yaml AR-001 to AR-005).
One YAML file per record: `GR-0001.yaml`, `GR-0002.yaml`, … Template: `00-system/templates/Governance Record Template.yaml`.

A record is what makes a status change legitimate. The validator (E092–E098) checks that every object in an
approved state has a record for its current version, that the record holds one decision per required governance
level, that deciders hold the right role and are neither proposer nor owner, and that existing records are never edited.

No records exist yet: no knowledge object has been approved.
