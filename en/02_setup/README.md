# Chapter 2 Environment Setup, Installation, and Deployment

This chapter applies the concepts from Chapter 1 to a local installation.

Check the system requirements, choose an installation method, run the setup wizard, and verify the result. Skip “Search Engine” and “Channels” initially. A single extension failure can interrupt setup. A working baseline makes it easier to isolate any problems when you enable these features later.

## Chapter Overview

- **[2.1 System Requirements and Preflight Checks](2.1_requirements.md)** covers Node.js versions, network connectivity, and prerequisites for accounts and credentials.
- **[2.2 Installing OpenClaw](2.2_installation.md)** walks you through the recommended one-step installation script, alternative installation methods, and version management strategies.
- **[2.3 The Setup Wizard and Initial Configuration](2.3_onboarding.md)** shows you how to run the `openclaw onboard` wizard, complete the minimum configuration, and identify what the wizard creates in your workspace.
- **[2.4 Setting Up the Daemon and Verifying Availability](2.4_gateway_service.md)** explains how to manage the background service and verify that the system works using a local-only checklist.
- **[2.5 Chapter Summary](summary.md)** reviews the key points and recommends next steps.

## Learning Objectives

The exercises cover four skills.
1. **Check your environment** against the runtime requirements.
2. **Install and configure OpenClaw** with the official tools.
3. **Verify availability** with standard diagnostic commands.
4. **Establish a baseline** for the hands-on exercises in later chapters.

**Scope**

If you already have an older installation, check your configuration format against the [version mapping and upgrade guide in Appendix F](../appendix/version_mapping.md) before deciding whether to migrate.

This guide covers macOS, Linux, and Windows (WSL2 recommended). For production deployments, we strongly recommend a Linux host running Docker, a reverse proxy, a process supervisor, and a strict least-privilege policy for user accounts.
