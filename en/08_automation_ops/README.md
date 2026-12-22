# Chapter 8 Automation and Secure Operations

Before you leave OpenClaw running unattended, answer three questions: when each job should run, what happens when a job fails or runs twice, and how an operator could trace a fault months later. Remote access and tool permissions also need to be locked down before launch.

This chapter starts with what hooks can observe and block. It then covers how to choose and configure fixed-time jobs and periodic checks, and ends with remote access and the security baseline.

## Chapter Overview

This chapter includes the following sections:

- **[8.1 The Hooks Lifecycle and Event Integration Points](8.1_hooks.md)**. Distinguish internal hooks from plugin hooks, and add observation and blocking logic to Gateway, session, message, and tool call events.
- **[8.2 Designing and Scheduling Recurring Jobs](8.2_cron_jobs.md)**. Create jobs that must run at specific times, and handle idempotency, overlap prevention, and retries.
- **[8.3 Periodic Checks: From Heartbeat to Automated Jobs](8.3_heartbeat.md)**. Check several sources in one job that stays silent when there is nothing to report, and migrate legacy Heartbeat settings.
- **[8.4 Remote Access: SSH, Tunneling into Private Networks, and Zero Trust](8.4_remote_access.md)**. Choose among SSH tunnels, Tailscale Serve, and other entry points, and understand what each one assumes about trust.
- **[8.5 Security Baseline and Audit Procedures](8.5_security_baseline.md)**. Start from a locked-down configuration, then verify it with diagnostic commands and audit records.
- **[8.6 Chapter Summary](summary.md)**. Review the key points and check your understanding.
