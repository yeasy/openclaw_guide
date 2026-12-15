# Chapter 8 Automation and Secure Operations

Earlier chapters covered local development, channel integration, and configuration. To run OpenClaw unattended around the clock, decide when each job should run, how it will recover from failure, and how an operator could trace a fault months later.

Build these controls into the architecture so individual workflows need fewer special cases. This chapter begins with the choice between fixed-time jobs and periodic checks, then covers hooks, scheduling, remote access, and security baselines.

Long-running systems need five governance capabilities:

- **Lifecycle management (Hooks)**. Attach filtering, auditing, and control logic to specific Gateway, session, agent, message, and other events. Keeping this logic separate prevents business code from growing indefinitely.
- **Unattended jobs (Cron Jobs)**. Use Cron to define tasks with precise timing requirements, such as “Generate a report every day at 3 p.m.” or “Send a summary every Monday.” Make jobs idempotent and ensure they can recover automatically from failures.
- **Periodic checks and proactive notifications**. For checks that warrant a notification only under certain conditions, such as “Check my inbox every 30 minutes and notify me if there’s an urgent email,” use a single `--every` automation job. Batch multiple checks into each run and return `NO_REPLY` to stay silent when there’s nothing to report. You don’t need a separate job for each check.
- **An auditable security baseline**. Go beyond reviewing logs after the fact. Build a structured audit model around four fields—actor, action, basis, and outcome—so you can trace and reconstruct every critical write.
- **Remote access control**. Balance accessibility with minimal exposure. Design remote entry points around zero trust, with strong authentication, least-privilege access, and an emergency response channel whose access you can revoke quickly.

## Chapter Overview

This chapter includes the following sections:

- **[8.1 The Hooks Lifecycle and Event Integration Points](8.1_hooks.md)**. Insert custom logic at key points in the core execution path to separate business code from system code.
- **[8.2 Designing and Scheduling Recurring Jobs](8.2_cron_jobs.md)**. Design idempotent, manageable background jobs that run automatically even when the system is unattended.
- **[8.3 Periodic Checks: From Heartbeat to Automated Jobs](8.3_heartbeat.md)**. Use standard automation jobs for periodic checks. This section covers migrating legacy Heartbeat configurations, defining checklists and active hours, and suppressing delivery.
- **[8.4 Remote Access: SSH, Tunneling into Private Networks, and Zero Trust](8.4_remote_access.md)**. Balance accessibility with minimal exposure to establish secure remote access.
- **[8.5 Security Baseline and Audit Procedures](8.5_security_baseline.md)**. Set up structured auditing so you can trace and reconstruct every critical write the system makes.
- **[8.6 Chapter Summary](summary.md)**. Review the key points and check your understanding.

## Learning Objectives

After reading this chapter, you’ll be able to:
1. **Design lifecycle hooks**. Extend the system by inserting custom logic at key points.
2. **Implement automation**. Design safe, predictable scheduled jobs.
3. **Secure remote access**. Manage remote access using zero-trust principles.
4. **Set up auditing**. Make every important system operation traceable.
