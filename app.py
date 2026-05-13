import streamlit as st
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

# ------------------------------------------------------------
# Page configuration
# ------------------------------------------------------------
st.set_page_config(
    page_title="APEX + OrionQ Interactive Demo",
    page_icon="🟢",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------------------------------------------
# Theme / CSS
# ------------------------------------------------------------
st.markdown(
    """
    <style>
    html, body, [class*="css"] {
        font-family: Helvetica, Arial, sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at top left, #073b2a 0%, #020403 34%, #000000 100%);
        color: #f3fff8;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #03140e 0%, #000000 100%);
        border-right: 1px solid rgba(32, 255, 141, 0.25);
    }

    h1, h2, h3, h4 {
        color: #dcffe9;
        letter-spacing: -0.03em;
    }

    p, li, div, span {
        color: #e5f8ed;
    }

    .hero {
        padding: 2rem;
        border-radius: 24px;
        background: linear-gradient(135deg, rgba(11, 122, 74, 0.36), rgba(0, 0, 0, 0.74));
        border: 1px solid rgba(35, 255, 145, 0.35);
        box-shadow: 0 0 50px rgba(16, 185, 129, 0.12);
        margin-bottom: 1.5rem;
    }

    .hero-title {
        font-size: 3rem;
        font-weight: 800;
        line-height: 1.02;
        color: #effff5;
        margin-bottom: 0.75rem;
    }

    .hero-subtitle {
        font-size: 1.15rem;
        color: #bdfad3;
        max-width: 980px;
    }

    .pill {
        display: inline-block;
        padding: 0.35rem 0.75rem;
        margin: 0.15rem;
        border-radius: 999px;
        background: rgba(20, 184, 100, 0.12);
        border: 1px solid rgba(35, 255, 145, 0.35);
        color: #b9ffd1;
        font-size: 0.85rem;
    }

    .card {
        padding: 1.2rem;
        border-radius: 20px;
        background: rgba(1, 12, 8, 0.78);
        border: 1px solid rgba(35, 255, 145, 0.22);
        box-shadow: 0 0 30px rgba(16, 185, 129, 0.08);
        min-height: 140px;
    }

    .play-card {
        padding: 1.25rem;
        border-radius: 20px;
        background: linear-gradient(180deg, rgba(10, 55, 37, 0.88), rgba(1, 8, 5, 0.92));
        border: 1px solid rgba(35, 255, 145, 0.35);
        box-shadow: 0 0 40px rgba(16, 185, 129, 0.10);
        margin-bottom: 1rem;
    }

    .metric-card {
        padding: 1rem;
        border-radius: 18px;
        background: linear-gradient(180deg, rgba(9, 82, 52, 0.48), rgba(1, 7, 5, 0.88));
        border: 1px solid rgba(35, 255, 145, 0.25);
    }

    .metric-value {
        font-size: 2rem;
        font-weight: 800;
        color: #39ff88;
    }

    .metric-label {
        color: #a6f5c0;
        font-size: 0.9rem;
    }

    .section-label {
        color: #39ff88;
        text-transform: uppercase;
        letter-spacing: 0.14em;
        font-size: 0.72rem;
        font-weight: 700;
        margin-bottom: 0.35rem;
    }

    .architecture-box {
        font-family: Helvetica, Arial, sans-serif;
        padding: 1rem;
        border-radius: 18px;
        background: rgba(0, 0, 0, 0.72);
        border: 1px solid rgba(35, 255, 145, 0.28);
        white-space: pre-wrap;
        color: #d7ffe4;
        line-height: 1.5;
    }

    .decision-good {
        color: #39ff88;
        font-weight: 800;
        font-size: 1.35rem;
    }

    .decision-monitor {
        color: #b7ff4a;
        font-weight: 800;
        font-size: 1.35rem;
    }

    .decision-review {
        color: #ffd84d;
        font-weight: 800;
        font-size: 1.35rem;
    }

    .decision-block {
        color: #ff9f43;
        font-weight: 800;
        font-size: 1.35rem;
    }

    div[data-testid="stMetricValue"] {
        color: #39ff88;
    }

    div[data-testid="stProgress"] > div > div > div > div {
        background-color: #22c55e;
    }

    .footer-note {
        color: #9feab8;
        font-size: 0.9rem;
        border-top: 1px solid rgba(35, 255, 145, 0.2);
        padding-top: 1rem;
        margin-top: 2rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# Data model
# ------------------------------------------------------------
@dataclass
class UseCase:
    title: str
    short_name: str
    interface_link: str
    what_it_does: str
    customer_value: List[str]
    revenue_stream: List[str]
    architecture_touchpoints: List[str]
    demo_moment: str
    risk_controls: List[str]
    kpis: Dict[str, str]
    regulation_references: List[str]


USE_CASES: List[UseCase] = [
    UseCase(
        title="Use Case 1 — Governed Lead Qualification",
        short_name="Governed Lead Qualification",
        interface_link="This interface can link to OrionQ's Lead Qualification Agent and APEX's governance scoring layer.",
        what_it_does="The user can change account signals, explanation quality, EU-data status, and proxy-variable risk to see how APEX changes the control path.",
        customer_value=[
            "Improves seller trust in AI-generated lead scores.",
            "Reduces wasted outreach to poor-fit accounts.",
            "Shows evidence behind each qualification decision.",
            "Creates a defensible decision record for enterprise buyers.",
        ],
        revenue_stream=[
            "Premium governance add-on for regulated or enterprise revenue teams.",
            "Usage-based pricing per governed lead decision.",
            "Advanced explainability tier for sales operations leaders.",
        ],
        architecture_touchpoints=[
            "Lead Qualification Agent",
            "CRM data",
            "Marketing activity data",
            "APEX Trust Score",
            "ATLAS risk scoring",
            "Audit evidence store",
        ],
        demo_moment="The user adjusts lead signals and sees whether the agent can prioritize the account autonomously, stay human-on-the-loop, or require approval.",
        risk_controls=[
            "Bias and proxy-variable monitoring",
            "Confidence thresholds",
            "Evidence-backed explanation",
            "Human approval for strategic or regulated accounts",
        ],
        kpis={"Trust Score": "89", "Override Rate": "12%", "Audit Coverage": "99%"},
        regulation_references=[
            "GDPR — international companies with business, customers, prospects, or employees in the EU may be regulated when personal data is processed for profiling, lead scoring, or automated decision support.",
            "EU AI Act — relevant where AI-enabled scoring, profiling, or decision support may require logging, transparency, risk management, and human oversight depending on use context.",
            "FTC Act Section 5 — relevant when AI scoring, prioritization, or sales claims could become unfair, deceptive, or insufficiently substantiated in U.S. commerce.",
        ],
    ),
    UseCase(
        title="Use Case 2 — Human-Approved Outreach",
        short_name="Human-Approved Outreach",
        interface_link="This interface can link to OrionQ's Outreach Agent, messaging workflows, and APEX's approval queue.",
        what_it_does="The user can change channel, consent quality, unsupported claim risk, and customer impact to decide whether outreach can proceed.",
        customer_value=[
            "Accelerates follow-up without sacrificing control.",
            "Prevents unsupported claims from reaching customers.",
            "Gives managers a fast review surface.",
            "Builds confidence in AI-assisted communication.",
        ],
        revenue_stream=[
            "Enterprise communications governance module.",
            "Charge per reviewed or governed outbound action.",
            "Bundle with regulated-industry workflows.",
        ],
        architecture_touchpoints=[
            "Outreach Agent",
            "Email / SMS / voice / chat",
            "Policy engine",
            "Human review console",
            "Reviewer logs",
        ],
        demo_moment="The user reviews a generated message, sees risk flags, and chooses an approval outcome.",
        risk_controls=[
            "Unsupported claim detection",
            "Consent and channel policy checks",
            "Tone and brand review",
            "Approval before sensitive external send",
        ],
        kpis={"Messages Governed": "18.4K", "Blocked Claims": "214", "Approval SLA": "8.7m"},
        regulation_references=[
            "TCPA / FCC rules — relevant for automated calls, SMS outreach, artificial/prerecorded voice, and consent-based customer communications in the U.S.",
            "CAN-SPAM Act — relevant for commercial email controls such as opt-out handling, sender identification, and truthful subject lines.",
            "GDPR / ePrivacy principles — relevant when outreach uses EU personal data, consent, profiling, or legitimate-interest workflows.",
        ],
    ),
    UseCase(
        title="Use Case 3 — Opportunity Routing Accountability",
        short_name="Opportunity Routing Accountability",
        interface_link="This interface can link to OrionQ's Routing Agent and APEX's decision trace builder.",
        what_it_does="The user can adjust account segment, routing conflicts, account value, and fairness review requirements to see how routing controls change.",
        customer_value=[
            "Reduces account ownership friction.",
            "Makes routing explainable.",
            "Identifies routing drift.",
            "Improves speed-to-lead.",
        ],
        revenue_stream=[
            "Sales operations optimization package.",
            "Premium analytics for territory and ICP performance.",
            "Routing accountability dashboards for sales leadership.",
        ],
        architecture_touchpoints=[
            "Routing Agent",
            "Territory rules",
            "CRM ownership data",
            "Decision trace builder",
            "Drift monitoring",
        ],
        demo_moment="The user sees why an account is routed to a strategic team, public-sector queue, or sales operations escalation path.",
        risk_controls=[
            "Territory policy enforcement",
            "Strategic-account approval",
            "Routing drift alerts",
            "Override reason capture",
        ],
        kpis={"Correct Routing": "96%", "Avg Route Time": "21s", "Drift Status": "Low"},
        regulation_references=[
            "GDPR — relevant when routing decisions rely on personal data, profiling, or automated processing involving EU customers, prospects, or employees.",
            "Equal Credit Opportunity Act / fair lending principles — relevant if routing, prioritization, or recommendations affect financial-services opportunities or protected-class proxies.",
            "Internal sales governance and audit policies — relevant for account ownership, strategic account handling, and defensible routing decisions.",
        ],
    ),
    UseCase(
        title="Use Case 4 — Compliance Visibility Command Center",
        short_name="Compliance Visibility Command Center",
        interface_link="This interface can link to APEX dashboards, audit logs, policy versions, and ATLAS risk telemetry.",
        what_it_does="The user can simulate governance posture by adjusting audit coverage, policy coverage, evidence retention, backlog, drift, and audit mode.",
        customer_value=[
            "Makes AI behavior visible.",
            "Shortens security and procurement reviews.",
            "Provides evidence that controls are active.",
            "Helps move from pilot to production.",
        ],
        revenue_stream=[
            "Enterprise Trust Center module.",
            "Premium compliance reporting packages.",
            "Procurement accelerator for larger contracts.",
        ],
        architecture_touchpoints=[
            "APEX dashboard",
            "ATLAS telemetry",
            "Audit evidence store",
            "Policy engine",
            "Monitoring pipeline",
        ],
        demo_moment="The user tunes dashboard metrics and sees how governance posture changes from green to watch to action required.",
        risk_controls=[
            "Policy coverage tracking",
            "Audit completeness",
            "Risk heatmaps",
            "Compliance posture indicators",
        ],
        kpis={"Audit Coverage": "99.4%", "Policy Coverage": "96%", "High-Risk Unreviewed": "0"},
        regulation_references=[
            "SOC 2 control expectations — relevant for demonstrating security, availability, confidentiality, processing integrity, and privacy controls to enterprise buyers.",
            "GDPR accountability principle — relevant because organizations must be able to demonstrate compliant handling of personal data.",
            "HIPAA — relevant if workflows touch protected health information or healthcare-adjacent customer communications.",
        ],
    ),
    UseCase(
        title="Use Case 5 — Agent Reputation Scoring",
        short_name="Agent Reputation Scoring",
        interface_link="This interface can link to OrionQ's agent registry and APEX's agent performance telemetry.",
        what_it_does="The user can change agent accuracy, policy compliance, explainability, prompt-injection exposure, drift, and autonomy scope.",
        customer_value=[
            "Shows which agents are ready for autonomy.",
            "Supports safer workflow expansion.",
            "Creates multi-agent transparency.",
            "Shows which agents need tuning.",
        ],
        revenue_stream=[
            "Agent observability and governance analytics tier.",
            "Agent certification package.",
            "Managed governance service.",
        ],
        architecture_touchpoints=[
            "Agent registry",
            "Evaluation pipeline",
            "Override telemetry",
            "ATLAS scoring",
            "APEX dashboard",
        ],
        demo_moment="The user compares agent reputation scores and decides which agents can operate autonomously, under monitoring, or with approval gates.",
        risk_controls=[
            "Agent-level trust thresholds",
            "Autonomy permissions",
            "Evaluation checkpoints",
            "Prompt and model version tracking",
        ],
        kpis={"Top Agent Trust": "94", "Lowest Agent Trust": "76", "Autonomous Eligible": "3/5"},
        regulation_references=[
            "EU AI Act — relevant for governance, logging, risk management, transparency, and human oversight of higher-risk AI systems.",
            "EEOC algorithmic fairness guidance — relevant when AI agents influence hiring, employment, training, promotion, or workforce-related decisions.",
            "NIST AI Risk Management Framework — not a regulation, but useful as an enterprise governance reference for mapping, measuring, managing, and governing AI risk.",
        ],
    ),
]


ARCHITECTURE_TEXT = """
Enterprise Data Sources
CRM | Marketing Automation | Voice | Chat | Email | SMS | Web Signals
        ↓
OrionQ Agentic Platform
Signal Intake → Lead Qualification → Account Research → Outreach → Routing → Next Best Action
        ↓
OrionQ Orchestration Layer
Task planning | Agent coordination | Tool execution | Workflow state
        ↓
APEX AI Governance Layer
Policy engine | Thresholds | Explainability | Audit logging | Decision traceability
        ↓
ATLAS AI Risk Engine
Hallucination risk | Prompt injection | Privacy exposure | Policy violation | Drift | Operational risk
        ↓
Decision Control Plane
Autonomous | Human-on-the-loop | Human approval | Escalate or block
        ↓
Enterprise Execution + Evidence
CRM updates | Customer outreach | Routing decisions | Dashboards | Audit trail | Governance telemetry
"""


# ------------------------------------------------------------
# UI helpers
# ------------------------------------------------------------
def pill(text: str) -> None:
    st.markdown(f"<span class='pill'>{text}</span>", unsafe_allow_html=True)


def card(title: str, body: str) -> None:
    st.markdown(
        f"""
        <div class="card">
            <div class="section-label">{title}</div>
            <div>{body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label: str, value: str) -> None:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_script(title: str, script: str, expanded: bool = True) -> None:
    with st.expander(f"Demo script — {title}", expanded=expanded):
        st.markdown(script)


def clamp(value: int, low: int = 0, high: int = 100) -> int:
    return max(low, min(high, value))


# ------------------------------------------------------------
# Risk threshold and decision logic
# ------------------------------------------------------------
def decision_label(
    risk_score: int,
    monitor_threshold: int,
    approval_threshold: int,
    escalation_threshold: int,
) -> Tuple[str, str, str]:
    if risk_score < monitor_threshold:
        return (
            "Autonomous execution approved",
            "decision-good",
            "The action can proceed automatically with audit logging.",
        )
    if risk_score < approval_threshold:
        return (
            "Human-on-the-loop monitoring",
            "decision-monitor",
            "The action can proceed while humans monitor, sample, and intervene if needed.",
        )
    if risk_score < escalation_threshold:
        return (
            "Human approval required",
            "decision-review",
            "The action pauses until a reviewer approves, edits, or rejects it.",
        )
    return (
        "Escalate or block before execution",
        "decision-block",
        "The action is too risky for normal approval and should be escalated, restricted, or blocked.",
    )


def render_threshold_controls(key_prefix: str) -> Tuple[int, int, int]:
    st.markdown("### Set your governance thresholds")
    st.caption(
        "Human-on-the-loop means the action can proceed, but monitoring, sampling, alerting, and intervention remain active."
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        monitor_threshold = st.slider(
            "Monitor threshold",
            min_value=0,
            max_value=80,
            value=35,
            key=f"{key_prefix}_monitor_threshold",
            help="Below this score, actions execute autonomously with audit logging. At or above this score, human-on-the-loop monitoring begins.",
        )
    with col2:
        approval_threshold = st.slider(
            "Approval threshold",
            min_value=monitor_threshold + 1,
            max_value=95,
            value=min(95, max(60, monitor_threshold + 1)),
            key=f"{key_prefix}_approval_threshold",
            help="At or above this score, the action pauses for human approval.",
        )
    with col3:
        escalation_threshold = st.slider(
            "Escalation threshold",
            min_value=approval_threshold + 1,
            max_value=100,
            value=min(100, max(82, approval_threshold + 1)),
            key=f"{key_prefix}_escalation_threshold",
            help="At or above this score, the action should escalate, restrict, or block.",
        )

    st.markdown(
        f"""
        <div class="architecture-box">
        0–{monitor_threshold - 1}: Autonomous with audit
        {monitor_threshold}–{approval_threshold - 1}: Human-on-the-loop monitoring
        {approval_threshold}–{escalation_threshold - 1}: Human approval required
        {escalation_threshold}–100: Escalate or block
        </div>
        """,
        unsafe_allow_html=True,
    )

    return monitor_threshold, approval_threshold, escalation_threshold


def render_decision_panel(
    risk_score: int,
    trust_score: int,
    reason: str,
    monitor_threshold: int,
    approval_threshold: int,
    escalation_threshold: int,
) -> None:
    decision, css_class, detail = decision_label(
        risk_score,
        monitor_threshold,
        approval_threshold,
        escalation_threshold,
    )

    st.markdown(
        f"""
        <div class="play-card">
            <div class="section-label">APEX Decision Control Plane</div>
            <div class="{css_class}">{decision}</div>
            <br>
            <b>Risk Score:</b> {risk_score}/100<br>
            <b>Trust Score:</b> {trust_score}/100<br>
            <b>User Thresholds:</b> monitor at {monitor_threshold}, approval at {approval_threshold}, escalate at {escalation_threshold}<br>
            <b>Decision Logic:</b> {detail}<br>
            <b>Reason:</b> {reason}
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(max(0, min(trust_score, 100)) / 100)


# ------------------------------------------------------------
# Header
# ------------------------------------------------------------
def render_header() -> None:
    st.markdown(
        """
        <div class="hero">
            <div class="section-label">Interactive Product Walkthrough</div>
            <div class="hero-title">APEX Governance for OrionQ Agentic AI</div>
            <div class="hero-subtitle">
                A playable green-on-black demo where the user can change risk conditions, set governance thresholds,
                inspect architecture touchpoints, and see how governed AI becomes a customer value driver and revenue stream.
            </div>
            <br>
            <span class="pill">Playable use cases</span>
            <span class="pill">Human-on-the-loop</span>
            <span class="pill">Risk thresholds</span>
            <span class="pill">Regulatory mapping</span>
            <span class="pill">Revenue expansion</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------
# Interactive use case simulations
# ------------------------------------------------------------
def play_lead_qualification() -> None:
    monitor_threshold, approval_threshold, escalation_threshold = render_threshold_controls("lead")
    st.markdown("### Governed lead qualification levers")

    col1, col2, col3 = st.columns(3)
    with col1:
        buying_intent = st.slider("Buying intent signal", 0, 100, 78)
        account_fit = st.slider("ICP / account fit", 0, 100, 84)
        source_quality = st.slider("Lead source quality", 0, 100, 72)
    with col2:
        data_sensitivity = st.slider("Personal data sensitivity", 0, 100, 35)
        eu_data_subject = st.toggle("EU data subject involved", value=True)
        protected_proxy = st.toggle("Protected-class proxy risk", value=False)
    with col3:
        model_confidence = st.slider("Model confidence", 0, 100, 86)
        explanation_quality = st.slider("Explanation quality", 0, 100, 80)
        strategic_account = st.toggle("Strategic account", value=True)

    risk_score = int(
        (data_sensitivity * 0.24)
        + ((100 - model_confidence) * 0.22)
        + ((100 - explanation_quality) * 0.18)
        + (18 if eu_data_subject else 0)
        + (22 if protected_proxy else 0)
        + (12 if strategic_account else 0)
        - (source_quality * 0.08)
    )
    risk_score = clamp(risk_score)

    trust_score = int(
        (buying_intent * 0.22)
        + (account_fit * 0.26)
        + (source_quality * 0.16)
        + (model_confidence * 0.24)
        + (explanation_quality * 0.16)
        - (risk_score * 0.16)
    )
    trust_score = clamp(trust_score)

    render_decision_panel(
        risk_score,
        trust_score,
        "Lead qualification risk increases when personal data, EU data subjects, proxy variables, weak explanations, or strategic-account handling are involved.",
        monitor_threshold,
        approval_threshold,
        escalation_threshold,
    )

    st.markdown("#### Generated explanation")
    st.write(
        f"The account is scored using buying intent ({buying_intent}), account fit ({account_fit}), source quality ({source_quality}), "
        f"model confidence ({model_confidence}), and explanation quality ({explanation_quality}). APEX increases oversight when EU data subject status, "
        f"sensitive personal data, protected-class proxy risk, or strategic-account status is present."
    )


def play_outreach() -> None:
    monitor_threshold, approval_threshold, escalation_threshold = render_threshold_controls("outreach")
    st.markdown("### Customer outreach governance levers")

    col1, col2 = st.columns([1.1, 0.9])
    with col1:
        message = st.text_area(
            "AI-generated outreach draft",
            "Hi Jordan — based on your recent interest in private 5G, NorthStar Telecom may be able to help modernize your branch network operations. Would you be open to a short discussion this week?",
            height=150,
        )
        reviewer_action = st.radio(
            "Choose reviewer action",
            ["Approve", "Approve with edits", "Reject", "Escalate"],
            horizontal=True,
        )
        channel = st.selectbox("Outbound channel", ["Email", "SMS", "Voice", "Chat"])
    with col2:
        unsupported_claims = st.slider("Unsupported claim risk", 0, 100, 45)
        consent_quality = st.slider("Consent quality", 0, 100, 68)
        privacy_exposure = st.slider("Privacy exposure", 0, 100, 38)
        customer_impact = st.slider("Customer impact", 0, 100, 62)
        regulated = st.toggle("Regulated customer", value=True)

    channel_risk = {"Email": 8, "SMS": 22, "Voice": 25, "Chat": 10}[channel]
    risk_score = int(
        (unsupported_claims * 0.28)
        + ((100 - consent_quality) * 0.24)
        + (privacy_exposure * 0.20)
        + (customer_impact * 0.16)
        + channel_risk
        + (16 if regulated else 0)
    )
    risk_score = clamp(risk_score)
    trust_score = clamp(100 - int(risk_score * 0.62) + int(consent_quality * 0.08))

    render_decision_panel(
        risk_score,
        trust_score,
        "Outreach risk increases when consent is weak, claims are unsupported, privacy exposure is high, or the channel is SMS/voice with stricter consent expectations.",
        monitor_threshold,
        approval_threshold,
        escalation_threshold,
    )

    st.markdown("#### Audit preview")
    st.json(
        {
            "agent": "Outreach Agent",
            "channel": channel,
            "reviewer_action": reviewer_action,
            "message_length": len(message),
            "risk_score": risk_score,
            "trust_score": trust_score,
            "policy_triggered": regulated or unsupported_claims > 40 or consent_quality < 70 or channel in ["SMS", "Voice"],
            "audit_status": "captured",
        }
    )


def play_routing() -> None:
    monitor_threshold, approval_threshold, escalation_threshold = render_threshold_controls("routing")
    st.markdown("### Opportunity routing governance levers")

    col1, col2, col3 = st.columns(3)
    with col1:
        account_value = st.slider("Estimated account value", 0, 100, 82)
        urgency = st.slider("Speed-to-lead urgency", 0, 100, 76)
        account_segment = st.selectbox("Account segment", ["Commercial", "Enterprise", "Strategic", "Public Sector"])
    with col2:
        territory_fit = st.slider("Territory fit", 0, 100, 65)
        routing_confidence = st.slider("Routing confidence", 0, 100, 79)
        rule_conflict_count = st.slider("Routing rule conflicts", 0, 5, 1)
    with col3:
        strategic_account = st.toggle("Named strategic account", value=True)
        territory_conflict = st.toggle("Territory conflict detected", value=False)
        fairness_review_required = st.toggle("Fairness review required", value=False)

    segment_risk = {"Commercial": 4, "Enterprise": 10, "Strategic": 18, "Public Sector": 24}[account_segment]
    risk_score = int(
        ((100 - routing_confidence) * 0.28)
        + (35 if territory_conflict else 0)
        + (18 if strategic_account else 0)
        + (account_value * 0.10)
        + (rule_conflict_count * 7)
        + segment_risk
        + (18 if fairness_review_required else 0)
    )
    risk_score = clamp(risk_score)

    trust_score = int(
        (territory_fit * 0.30)
        + (routing_confidence * 0.38)
        + (urgency * 0.10)
        - (rule_conflict_count * 6)
        - (20 if territory_conflict else 0)
    )
    trust_score = clamp(trust_score)

    route = "Strategic Sales Team" if strategic_account or account_value > 75 or account_segment == "Strategic" else "Regional Sales Queue"
    if account_segment == "Public Sector":
        route = "Public Sector Specialist Queue"
    if territory_conflict and risk_score >= approval_threshold:
        route = "Escalate to Sales Operations"

    render_decision_panel(
        risk_score,
        trust_score,
        f"Recommended route: {route}. Routing oversight increases when account value, rule conflicts, territory conflict, public-sector handling, or fairness review requirements are present.",
        monitor_threshold,
        approval_threshold,
        escalation_threshold,
    )

    st.markdown("#### Routing trace")
    st.code(
        f"""
Signal Intake Agent → Lead Qualification Agent → Routing Agent
Account segment: {account_segment}
Account value: {account_value}
Territory fit: {territory_fit}
Routing confidence: {routing_confidence}
Routing rule conflicts: {rule_conflict_count}
Strategic account: {strategic_account}
Territory conflict: {territory_conflict}
Fairness review required: {fairness_review_required}
Final route: {route}
        """.strip()
    )


def play_compliance() -> None:
    monitor_threshold, approval_threshold, escalation_threshold = render_threshold_controls("compliance")
    st.markdown("### Compliance visibility governance levers")

    col1, col2, col3 = st.columns(3)
    with col1:
        audit_coverage = st.slider("Audit coverage", 0, 100, 99)
        policy_coverage = st.slider("Policy coverage", 0, 100, 96)
        evidence_retention = st.slider("Evidence retention completeness", 0, 100, 92)
    with col2:
        high_risk_backlog = st.slider("Unreviewed high-risk actions", 0, 50, 0)
        drift_alerts = st.slider("Open drift alerts", 0, 20, 2)
        data_residency_gap = st.toggle("Data residency gap detected", value=False)
    with col3:
        override_rate = st.slider("Human override rate", 0, 100, 18)
        blocked_actions = st.slider("Blocked unsafe actions", 0, 500, 143)
        audit_mode = st.selectbox("Customer audit mode", ["Standard", "SOC 2", "GDPR", "HIPAA-sensitive"])

    audit_mode_risk = {"Standard": 4, "SOC 2": 10, "GDPR": 16, "HIPAA-sensitive": 24}[audit_mode]
    posture_score = int(
        (audit_coverage * 0.24)
        + (policy_coverage * 0.24)
        + (evidence_retention * 0.18)
        + ((100 - override_rate) * 0.10)
        + (16 if high_risk_backlog == 0 else max(0, 16 - high_risk_backlog))
        + (8 if drift_alerts < 5 else 0)
        - audit_mode_risk
        - (18 if data_residency_gap else 0)
    )
    posture_score = clamp(posture_score)
    risk_score = 100 - posture_score

    render_decision_panel(
        risk_score,
        posture_score,
        "Governance posture improves when audit, policy, and evidence coverage are high, and weakens when backlog, drift, residency gaps, or sensitive audit modes are present.",
        monitor_threshold,
        approval_threshold,
        escalation_threshold,
    )

    st.markdown("#### Command center readout")
    st.table(
        {
            "Metric": [
                "Audit coverage",
                "Policy coverage",
                "Evidence retention",
                "High-risk backlog",
                "Drift alerts",
                "Override rate",
                "Blocked unsafe actions",
                "Audit mode",
            ],
            "Value": [
                f"{audit_coverage}%",
                f"{policy_coverage}%",
                f"{evidence_retention}%",
                high_risk_backlog,
                drift_alerts,
                f"{override_rate}%",
                blocked_actions,
                audit_mode,
            ],
        }
    )


def play_agent_reputation() -> None:
    monitor_threshold, approval_threshold, escalation_threshold = render_threshold_controls("agent")
    st.markdown("### Agent reputation governance levers")

    agent = st.selectbox(
        "Select agent",
        [
            "Lead Qualification Agent",
            "Outreach Agent",
            "Routing Agent",
            "Customer Interaction Agent",
            "Account Research Agent",
        ],
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        accuracy = st.slider("Task accuracy", 0, 100, 88)
        policy_compliance = st.slider("Policy compliance", 0, 100, 92)
        explainability_score = st.slider("Explainability score", 0, 100, 84)
    with col2:
        override_rate = st.slider("Human override rate", 0, 100, 16)
        hallucination_rate = st.slider("Hallucination / unsupported claim rate", 0, 25, 3)
        prompt_injection_events = st.slider("Prompt injection events", 0, 25, 2)
    with col3:
        drift_level = st.slider("Drift level", 0, 100, 18)
        customer_impact = st.slider("Customer impact exposure", 0, 100, 55)
        autonomy_scope = st.selectbox(
            "Requested autonomy scope",
            ["Internal only", "CRM updates", "Customer-facing drafts", "Customer-facing execution"],
        )

    autonomy_risk = {
        "Internal only": 4,
        "CRM updates": 12,
        "Customer-facing drafts": 20,
        "Customer-facing execution": 32,
    }[autonomy_scope]

    reputation = int(
        (accuracy * 0.25)
        + (policy_compliance * 0.24)
        + (explainability_score * 0.18)
        + ((100 - override_rate) * 0.14)
        + ((25 - hallucination_rate) * 0.6)
        - (prompt_injection_events * 0.9)
        - (drift_level * 0.10)
        - (customer_impact * 0.04)
        - autonomy_risk
    )
    reputation = clamp(reputation)
    risk_score = 100 - reputation

    if reputation >= 85 and autonomy_scope != "Customer-facing execution":
        autonomy = "Eligible for broader autonomous execution in approved low-risk workflows"
    elif reputation >= 70:
        autonomy = "Eligible for human-on-the-loop supervised execution"
    else:
        autonomy = "Requires approval gates, monitoring, and tuning before expanded autonomy"

    render_decision_panel(
        risk_score,
        reputation,
        f"{agent} reputation reflects quality, compliance, explainability, overrides, hallucination rate, adversarial exposure, drift, customer impact, and autonomy scope. {autonomy}.",
        monitor_threshold,
        approval_threshold,
        escalation_threshold,
    )

    st.markdown("#### Agent profile")
    st.json(
        {
            "agent": agent,
            "requested_autonomy_scope": autonomy_scope,
            "reputation_score": reputation,
            "autonomy_recommendation": autonomy,
            "recommended_next_action": "expand autonomy"
            if reputation >= 85
            else "monitor and tune"
            if reputation >= 70
            else "restrict and retrain",
        }
    )


# ------------------------------------------------------------
# Section renderers
# ------------------------------------------------------------
def render_regulation_references(use_case: UseCase) -> None:
    st.markdown("### Regulation and governance references")
    st.caption(
        "Practical reference points for scoping controls. This is not legal advice, but it helps connect each workflow to real enterprise governance concerns."
    )
    for item in use_case.regulation_references:
        st.markdown(f"- {item}")


def render_architecture(context_title: Optional[str] = None) -> None:
    st.markdown("## Architecture Walkthrough")
    render_section_script(
        "Architecture Walkthrough",
        """
        This is where the playable interface connects to the actual OrionQ architecture. OrionQ agents continue to qualify leads, draft outreach, route opportunities, and recommend next actions. APEX sits around those actions as a governance control plane, and ATLAS scores risk before execution.

        The important design principle is that governance is applied at decision points, not as a blanket slowdown across every workflow. This allows low-risk actions to proceed while higher-risk actions receive monitoring, approval, or escalation.
        """,
        expanded=False if context_title else True,
    )

    if context_title:
        st.success(f"Architecture view automatically shown for: {context_title}")

    st.markdown(f"<div class='architecture-box'>{ARCHITECTURE_TEXT}</div>", unsafe_allow_html=True)

    st.markdown("### Governance routing model")
    st.table(
        {
            "Risk Band": ["Low", "Medium", "High", "Restricted"],
            "Control Path": [
                "Autonomous with audit",
                "Human-on-the-loop monitoring",
                "Human approval required",
                "Block or escalate",
            ],
            "Example": [
                "Internal summary or low-risk CRM note",
                "Lead prioritization or sampled outreach",
                "Customer-facing regulated outreach",
                "Unsupported claim or unauthorized tool action",
            ],
        }
    )


def render_revenue_model(context_title: Optional[str] = None) -> None:
    st.markdown("## Revenue Model Expansion")
    render_section_script(
        "Revenue Model Expansion",
        """
        Governance becomes a monetizable enterprise capability. Customers with higher risk, higher volume, or regulated workflows will pay for configurable oversight, audit evidence, policy controls, and governance reporting.

        The commercial message is simple: trustworthy automation expands deal size and reduces enterprise procurement friction.
        """,
        expanded=False if context_title else True,
    )

    if context_title:
        st.success(f"Revenue model automatically shown for: {context_title}")

    col1, col2, col3 = st.columns(3)
    with col1:
        card(
            "Enterprise Trust Add-On",
            "Premium module for auditability, policy enforcement, risk scoring, explainability, and compliance visibility.",
        )
    with col2:
        card(
            "Usage-Based Governance",
            "Price per governed AI action, reviewed outreach, scored lead, or audited workflow event.",
        )
    with col3:
        card(
            "Managed Governance Service",
            "Offer policy tuning, risk review, agent evaluation, and governance reporting as a recurring service.",
        )

    st.markdown("### Example packaging")
    st.table(
        {
            "Tier": ["Core", "Enterprise", "Regulated Industry", "Strategic Governance"],
            "Includes": [
                "Basic audit logging and trust score",
                "Policy engine, approval workflows, dashboards",
                "Advanced risk scoring, compliance reports, privacy controls",
                "Agent reputation, custom policies, managed reviews",
            ],
            "Commercial Motion": [
                "Included in platform",
                "Premium add-on",
                "Industry package",
                "High-touch enterprise service",
            ],
        }
    )


def render_interactive_playground() -> None:
    st.markdown("## Interactive Use Case Playground")

    selected_title = st.selectbox(
        "Choose a use case to play with",
        [uc.title for uc in USE_CASES],
        key="main_use_case_selector",
    )
    use_case = next(uc for uc in USE_CASES if uc.title == selected_title)

    st.markdown(f"### {use_case.title}")
    render_section_script(
        use_case.short_name,
        """
        Change the operating conditions and see how APEX changes the governance path. Low-risk actions can run autonomously, medium-risk actions can move with human-on-the-loop monitoring, and higher-risk actions can require approval or escalation.

        Move the governance thresholds first, then change the workflow-specific levers. The goal is to show configurable governance instead of a one-size-fits-all human review model.
        """,
    )

    st.info(use_case.interface_link)
    st.write(use_case.what_it_does)

    if "Lead Qualification" in use_case.title:
        play_lead_qualification()
    elif "Outreach" in use_case.title:
        play_outreach()
    elif "Routing" in use_case.title:
        play_routing()
    elif "Compliance" in use_case.title:
        play_compliance()
    elif "Agent Reputation" in use_case.title:
        play_agent_reputation()

    st.markdown("---")
    render_regulation_references(use_case)

    st.markdown("---")
    st.markdown("### How this better serves OrionQ customers")
    customer_cols = st.columns(2)
    for idx, item in enumerate(use_case.customer_value):
        with customer_cols[idx % 2]:
            st.markdown(f"✅ {item}")

    st.markdown("### Additional revenue stream opportunity")
    revenue_cols = st.columns(3)
    for idx, item in enumerate(use_case.revenue_stream):
        with revenue_cols[idx % 3]:
            card("Monetization path", item)

    st.markdown("### Architecture touchpoints")
    for item in use_case.architecture_touchpoints:
        pill(item)

    st.markdown("### Governance and risk controls")
    for item in use_case.risk_controls:
        st.markdown(f"- {item}")

    st.markdown("---")
    render_architecture(context_title=use_case.title)

    st.markdown("---")
    render_revenue_model(context_title=use_case.title)


def render_summary() -> None:
    st.markdown("## Summary")
    render_section_script(
        "Summary",
        """
        This walkthrough shows how OrionQ can connect agentic revenue execution to APEX governance and ATLAS risk scoring. The user can change risk conditions, set thresholds, and see each action move between autonomous execution, human-on-the-loop monitoring, human approval, and escalation.

        Start with the Use Case Playground. Pick a workflow, adjust the thresholds, and then change the risk inputs. The interface makes governance tangible instead of abstract.
        """,
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("AI Trust Score", "89")
    with c2:
        metric_card("Governed Actions", "48.2K")
    with c3:
        metric_card("Audit Coverage", "99.4%")
    with c4:
        metric_card("High-Risk Unreviewed", "0")

    st.markdown("### Product message")
    st.info(
        "OrionQ shows customers how AI can act. APEX shows customers why they can trust it. Together, they create enterprise-grade revenue automation with embedded governance."
    )

    st.markdown("### What the user can play with")
    st.markdown(
        "- Set custom risk thresholds for autonomy, human-on-the-loop monitoring, approval, and escalation.\n"
        "- Change use-case-specific governance levers.\n"
        "- See risk score, trust score, and control path update in real time.\n"
        "- Connect each use case to architecture, regulation references, customer value, and revenue expansion."
    )


# ------------------------------------------------------------
# Main app
# ------------------------------------------------------------
def main() -> None:
    render_header()

    with st.sidebar:
        st.markdown("# APEX Demo")
        st.caption("Interactive green-on-black walkthrough")
        page = st.radio(
            "Navigate",
            ["Summary", "Use Case Playground", "Architecture", "Revenue Model"],
        )

    if page == "Summary":
        render_summary()
    elif page == "Use Case Playground":
        render_interactive_playground()
    elif page == "Architecture":
        render_architecture()
    elif page == "Revenue Model":
        render_revenue_model()

    st.markdown(
        """
        <div class="footer-note">
            Interactive prototype for demonstrating embedded governance infrastructure, human-on-the-loop oversight,
            explainability, AI action risk scoring, regulatory mapping, and revenue expansion around OrionQ's agentic AI platform.
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
