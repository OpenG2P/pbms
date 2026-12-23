# OpenG2P PBMS Platform Helm Chart

Templates and base images. Install the `openg2p-pbms` chart from `pbms-connectors`, which depends on this one.

This contains the following components:

- PBMS Odoo Package (Odoo + PostgreSQL)
- PBMS Background Tasks (API, Celery)
- MinIO
- Partner signing key (PKCS#12) and Partner Management key lookup
