# Chapter 9 The Gateway Control Plane and Protocols

Channel messages, the Control UI, and device nodes all connect through the Gateway. This chapter explains how the Gateway verifies each connection, sends requests to the right agent and session, and lets clients return to a reliable state after a disconnect, a duplicate submission, or a missed event.

## Chapter Overview

This chapter contains the following sections:

- **[9.1 Architecture Overview and the Five-Plane Framework](9.1_architecture_overview.md)**: Divide the Gateway’s responsibilities into five planes: control, data, context, trust, and observability.
- **[9.2 Control Plane Responsibilities and Boundaries](9.2_control_plane.md)**: See which mechanisms handle authentication, routing, session management, policy enforcement, and failure recovery, and what falls outside the control plane.
- **[9.3 Connection Lifecycle: Handshakes, Authentication, and Heartbeats](9.3_ws_handshake.md)**: Follow the order of the WebSocket handshake, the credentials it uses, roles and scopes, keepalives, and reconnection.
- **[9.4 Event Idempotency and Consistency Guarantees](9.4_event_idempotency.md)**: Retry safely with `idempotencyKey`, and use gaps in `seq` to decide when to reload state.
- **[9.5 Channel Pairing and Establishing Local Trust](9.5_pairing_trust.md)**: Distinguish device pairing, channel sender pairing, and setup codes, and learn how to rotate and revoke tokens.
- **[9.6 Chapter Summary](summary.md)**: Review the key takeaways and check your understanding.
