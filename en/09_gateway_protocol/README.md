# Chapter 9 The Gateway Control Plane and Protocols

The Gateway uses protocols and state machines to keep distributed agents predictable, recoverable, and auditable. This chapter examines control plane responsibilities, connection lifecycles, event consistency, device pairing, and trust.

Even with the same model, a change in control plane design can substantially affect stability and security.

## Chapter Overview

This chapter contains the following sections:

- **[9.1 Architecture Overview and the Five-Plane Framework](9.1_architecture_overview.md)**: Develop a unified view of system design through five planes: control, data, context, trust, and observability.
- **[9.2 Control Plane Responsibilities and Boundaries](9.2_control_plane.md)**: Examine the control plane’s five main responsibilities: authentication, routing, session management, policy enforcement, and failure recovery.
- **[9.3 Connection Lifecycle: Handshakes, Authentication, and Heartbeats](9.3_ws_handshake.md)**: Understand the full lifecycle of persistent WebSocket connections, including the handshake, authentication, and keepalive mechanisms.
- **[9.4 Event Idempotency and Consistency Guarantees](9.4_event_idempotency.md)**: Learn how to maintain idempotency and consistency in event-driven systems. Use `idempotencyKey` to handle retries of operations with side effects and gaps in `seq` to trigger state refreshes.
- **[9.5 Channel Pairing and Establishing Local Trust](9.5_pairing_trust.md)**: Understand the respective roles and limits of channel sender pairing, device pairing, setup codes, and bootstrap tokens, along with procedures for revocation and rotation.
- **[9.6 Chapter Summary](summary.md)**: Review the key takeaways and assess your understanding.

## Learning Objectives

After reading this chapter, you will be able to:
1. **Understand the architecture**: Explain the Gateway’s overall design from the perspective of the control plane.
2. **Understand the protocol**: Describe the full lifecycle of a WebSocket connection.
3. **Ensure consistency**: Design mechanisms for idempotency and consistency in event-driven systems.
4. **Establish trust**: Use device pairing and secret management to establish a secure foundation for trust.
