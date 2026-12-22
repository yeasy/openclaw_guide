# Chapter 2 Environment Setup, Installation, and Deployment

To use OpenClaw, you first need to install it on your own machine and confirm that a model replies. This chapter does that in four steps: check the system requirements, choose an installation method, complete the initial configuration with the wizard, and verify the result.

You can skip search, channels, and skills in the first setup. Enable them one at a time once the minimal configuration works, so that problems are easy to locate.

## Chapter Overview

- **[2.1 System Requirements and Preflight Checks](2.1_requirements.md)** covers hardware, Node.js versions, network access, permissions, and credentials.
- **[2.2 Installing OpenClaw](2.2_installation.md)** covers installation with the official script, npm, or Docker, along with upgrades and rollbacks.
- **[2.3 The Setup Wizard and Initial Configuration](2.3_onboarding.md)** explains how the guided flow differs from the full wizard, what to choose for each option, and which files the wizard creates in your workspace.
- **[2.4 Setting Up the Daemon and Verifying Availability](2.4_gateway_service.md)** covers running in the foreground and as a background service, with a checklist that needs no external channel.
- **[2.5 Chapter Summary](summary.md)** reviews the key points and includes a self-check.

**Scope**

This chapter covers macOS, Linux, and Windows. If you already have an older installation, check your configuration format against the [version mapping and upgrade guide in Appendix F](../appendix/version_mapping.md) before deciding whether to migrate.
