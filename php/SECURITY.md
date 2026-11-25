# Security

Keep config, keys, hashes and PHP components outside public/. Hosts must enforce HTTPS, CSRF, rate limits, authorization, setup locking and one-time admin bootstrap. Never download executable code during installation. Optional module-specific security requirements are documented in php-plugins. Report vulnerabilities privately to the repository owner.

The Vanilla starter is a single-admin baseline, not an audited production authentication service. Serve only public/ over HTTPS, restrict private var/ storage to the PHP service account, and initialize through the private CLI procedure. Review throttling, recovery and deployment controls before production adoption.
