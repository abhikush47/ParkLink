# -*- coding: utf-8 -*-
"""
project_content.py
Structured text, tables, callouts, and figure references for:
WHY WE CHOSE PARKLINK AS OUR 8TH-SEMESTER MAJOR PROJECT
KIIT Deemed to be University, Bhubaneswar
"""

METADATA = {
    "title": "WHY WE CHOSE PARKLINK AS OUR 8TH-SEMESTER MAJOR PROJECT",
    "subtitle": "A Real-World Approach to Smart Vehicle Communication, Privacy-Aware Parking Assistance and Cloud-Based Software Engineering",
    "institution": "KIIT Deemed to be University, Bhubaneswar, Odisha, India",
    "school": "School of Computer Engineering",
    "department": "Department of Computer Science and Engineering",
    "degree": "Bachelor of Technology (B.Tech) in Computer Science and Engineering",
    "semester": "8th Semester — Final Year Major Project",
    "academic_year": "2026 – 2027",
    "date": "November 2026",
    "project_name": "ParkLink",
    "tagline": "Your Vehicle. One Scan. Instant Connection.",
    "doc_code": "KIIT-CSE-2026-MP-08"
}

# -------------------------------------------------------------
# CHAPTER CONTENT DEFINITIONS
# -------------------------------------------------------------

CHAPTERS = [
    {
        "id": "ch1_cover",
        "number": "1.0",
        "title": "Cover Page and Academic Metadata",
        "paragraphs": [
            "Project Justification Report submitted in partial fulfillment of the requirements for the degree of Bachelor of Technology in Computer Science and Engineering at KIIT Deemed to be University, Bhubaneswar, Odisha, India.",
            "This document establishes the academic relevance, technical complexity, engineering architecture, and practical motivation behind selecting ParkLink as our 8th-semester major project."
        ]
    },
    {
        "id": "ch2_exec_summary",
        "number": "2.0",
        "title": "Executive Summary",
        "callout": "Academic Thesis: ParkLink is engineered not as a superficial QR generator or simple CRUD demo, but as a robust, privacy-preserving, event-driven communication infrastructure bridging physical parking spaces with cloud software engineering.",
        "paragraphs": [
            "Urbanization and the rapid proliferation of personal vehicular mobility across educational campuses, residential communities, and commercial districts have created acute parking congestion. Among the most pervasive daily friction points in these environments is the obstructed or blocked vehicle scenario: a driver finds their egress blocked by an unattended vehicle whose owner is in a lecture hall, laboratory, office workstation, or retail facility. The affected individual possesses no direct, frictionless, and secure mechanism to alert the vehicle owner. Conventional responses—such as searching on foot, relying on overloaded campus security guards, writing personal telephone numbers on windshield slips, or broadcasting chaotic pleas across informal WhatsApp groups—are severely inefficient, delayed, and fraught with serious personal privacy risks.",
            "ParkLink addresses this systemic communication void through an integrated, privacy-conscious digital mediation infrastructure. By pairing each registered vehicle with a permanent, dynamic Quick Response (QR) identifier mapped to an opaque cryptorandom token, ParkLink enables any individual equipped with a standard smartphone camera to initiate an instantaneous, structured communication workflow without downloading an application or revealing the personal telephone numbers of either party.",
            "From an academic and computer science perspective, ParkLink represents an exemplary final-year B.Tech capstone project. It bridges multiple foundational disciplines within the Computer Science and Engineering curriculum: Relational Database Management Systems (PostgreSQL, schema normalization, Row Level Security), Web Engineering (Next.js 15, Server-Side Rendering, TypeScript), Distributed Event-Driven Systems (PostgreSQL Change Data Capture, WebSockets), Asynchronous Notification Gateways (Telegram Bot API with cryptographic webhook HMAC verification), Information Security (cryptographic tokens, rate limiting, abuse mitigation), and Empirical Performance Benchmarking (k6 load testing, Vitest regression testing).",
            "This project justification document provides an exhaustive exposition of the rationales governing our project selection, our formal problem statement, technical architecture, core module design, research questions, empirical methodology, team structure, and future commercial roadmap. It articulates why ParkLink satisfies the rigorous criteria expected of an 8th-semester CSE major project at KIIT School of Computer Engineering."
        ]
    },
    {
        "id": "ch3_project_overview",
        "number": "3.0",
        "title": "Project Overview and Vision",
        "paragraphs": [
            "ParkLink is envisioned as a lightweight, privacy-preserving smart vehicle communication and parking assistance platform designed to resolve physical parking deadlocks in dense campus and urban environments. Rooted in the core positioning statement—'Your Vehicle. One Scan. Instant Connection.'—the platform transforms an ordinary physical parking space into a digitally mediated, interactive communication node.",
            "The operational philosophy of ParkLink is built upon three foundational tenets: Zero-Friction Ingress, Privacy-by-Design, and Deterministic Real-Time Resolution. Zero-friction ingress guarantees that a distressed or blocked driver standing in an outdoor parking zone does not encounter barriers to communication: they are not required to download an iOS or Android app from an app store, register an account, or navigate complex multi-step onboarding forms. Instead, standard native smartphone camera scanning instantly launches a lightweight, server-rendered progressive web interface.",
            "Privacy-by-design ensures that neither the vehicle owner's mobile phone number nor the visitor's personal identity is exposed during standard parking communications. By decoupling physical vehicle identification from direct telephonic identity, ParkLink eliminates the vulnerability surface associated with handwritten phone numbers left on dashboards.",
            "Deterministic real-time resolution replaces vague, open-ended phone calls with structured, 1-tap actionable alerts (e.g., 'Vehicle is blocking another vehicle', 'Vehicle headlights are left ON', 'Vehicle window appears open'). These alerts trigger immediate push notifications to the owner's active channels—specifically high-priority Telegram Bot messages equipped with interactive inline keyboard buttons—enabling the owner to acknowledge the incident ('I'm coming', 'Need 5 minutes', 'Vehicle moved') with a single tap, updating the visitor's viewport in real time via live WebSockets without page refreshes."
        ]
    },
    {
        "id": "ch4_background_context",
        "number": "4.0",
        "title": "Background and Problem Context",
        "figure": "diagram_1_problem_solution.png",
        "figure_caption": "Figure 1: Problem-to-Solution Conceptual Framework — Contrasting conventional parking friction and privacy exposure against ParkLink's privacy-preserving digital mediation.",
        "paragraphs": [
            "Institutional campuses such as KIIT Deemed to be University host thousands of students, faculty members, administrative staff, and visitors daily. In such high-density educational environments, parking infrastructure frequently operates near or beyond optimal capacity. Due to spatial limitations, designated parking lots outside academic buildings, student hostels, and administrative blocks often witness parallel parking, double parking, and unavoidable blocking of parked two-wheelers and four-wheelers.",
            "When an obstruction occurs, the blocked motorist experiences acute frustration and immediate operational delay. A rigorous analysis of current parking resolution behaviors reveals four pervasive failure modes:",
            "1. Manual Search and Physical Inquiries: The affected individual must abandon their vehicle and physically comb nearby classrooms, faculty cabins, or canteens in search of the driver. In a sprawling university campus, this manual approach routinely consumes 20 to 45 minutes, frequently fails entirely, and causes students and faculty to miss critical lectures, laboratory sessions, or scheduled meetings.",
            "2. Dependence on Campus Security Personnel: Confronted with an unresolvable blockage, motorists frequently seek assistance from campus security guards. However, security personnel rarely maintain real-time physical logs connecting vehicle license plates to specific classroom seatings or mobile numbers. Security intervention often escalates to towing or wheel-clamping, creating antagonistic friction between campus security and vehicle owners.",
            "3. Public Windshield Contact Notes: In an attempt to be courteous, some drivers place handwritten slips displaying their personal mobile phone numbers beneath their windshield wipers. While well-intentioned, this practice constitutes a severe privacy vulnerability. Unrestricted physical exposure of phone numbers in public parking lots enables identity harvesting, unsolicited telemarketing spam, stalking, harassment, and social engineering attacks, particularly impacting female drivers and students.",
            "4. Informal Social Messaging Groups: Many campus hostels and residential societies establish informal WhatsApp or Telegram groups to crowdsource parking resolutions. However, these groups suffer from low signal-to-noise ratios, notification fatigue, lack of accountability, and delayed message reads, rendering them ineffective for urgent parking clearance.",
            "These persistent challenges highlight a clear structural gap: modern vehicular hardware and mobile smartphones have evolved dramatically, yet the communication layer connecting vehicle owners in physical parking spaces remains primitive, uncoordinated, and insecure."
        ]
    },
    {
        "id": "ch5_why_we_chose",
        "number": "5.0",
        "title": "Why We Chose ParkLink for Our Major Project",
        "callout": "Core Motivation: We chose ParkLink because our team wanted to step beyond artificial demonstration projects and engineer a robust software solution addressing a daily problem, applying holistic Computer Science knowledge across databases, cloud infrastructure, cybersecurity, and real-time networks.",
        "paragraphs": [
            "The selection of an 8th-semester final-year major project is one of the most critical academic decisions in an undergraduate engineering curriculum. Rather than selecting an abstract academic demonstration or reimplementing a standard textbook problem (such as a generic e-commerce cart, library management system, or social media clone), our team intentionally chose ParkLink based on six compelling academic, technical, and practical justifications:",
            "5.1 A Genuine, Real-World Problem Worth Solving: Engineering education derives its ultimate value from solving tangible human problems. Vehicle obstruction and parking communication failures are experienced every single day across universities, corporate campuses, shopping centers, and apartment complexes. Developing a technological system that directly mitigates daily inconvenience, reduces road rage, and saves productive time offers immediate, observable social utility.",
            "5.2 Comprehensive Integration of Core Computer Science Disciplines: A high-caliber B.Tech capstone project must demonstrate proficiency across the computer science spectrum rather than isolating a single narrow topic. ParkLink demands the harmonious convergence of relational database design, asynchronous message queues, cloud-native deployments, cryptographic token schemes, real-time WebSocket communication, and responsive front-end human-computer interaction.",
            "5.3 Progression Beyond Conventional Academic CRUD Projects: A standard academic project frequently stops at basic Create, Read, Update, and Delete operations without addressing production realities. ParkLink is engineered as a hardened, production-grade cloud application featuring granular Row-Level Security (RLS), cryptographic webhook verification, multi-channel failover pipelines, automated load testing, and telemetry monitoring.",
            "5.4 Product Development and Entrepreneurial Potential: As final-year engineering students on the cusp of entering the technology industry, we sought a project that could evolve into a viable commercial SaaS (Software-as-a-Service) product beyond graduation. ParkLink presents a viable, scalable business model capable of expanding from university campuses to residential welfare associations (RWAs), IT corridors, hospitals, and commercial airports.",
            "5.5 Commitment to Privacy-Preserving Technology and Responsible Computing: In an era dominated by data harvesting and digital privacy concerns, ParkLink embodies the 'Privacy-by-Design' framework established by modern data protection regulations (such as GDPR and India's Digital Personal Data Protection Act). Creating an architecture where communication succeeds while keeping personal telephonic credentials strictly confidential demonstrates ethical and responsible software engineering.",
            "5.6 Empirical Research and Rigorous Scientific Evaluation: ParkLink allows the formulation of empirical research hypotheses and measurable performance benchmarks. We can quantitatively evaluate token resolution latency, webhook processing throughput, concurrent user limits via k6 load testing, and user satisfaction via standardized System Usability Scale (SUS) instruments."
        ]
    },
    {
        "id": "ch6_problem_statement",
        "number": "6.0",
        "title": "Formal Problem Statement",
        "paragraphs": [
            "In high-density vehicular environments—including higher education universities, corporate business parks, and residential complexes—unplanned physical vehicle obstructions regularly occur, leaving affected motorists unable to depart or maneuver. Existing resolution pathways rely on manual physical searching, intermediary security personnel, or the hazardous public display of personal contact numbers on vehicle windshields.",
            "These conventional approaches suffer from substantial operational latency (often exceeding 30 minutes), create significant campus productivity losses, risk interpersonal confrontation, and expose vehicle owners to privacy breaches, identity harvesting, and unsolicited contact.",
            "Consequently, there exists an acute, unmet engineering need for a scalable, lightweight, and privacy-preserving vehicle communication infrastructure that:",
            "1. Operates without requiring the scanning party to install dedicated mobile applications or perform complex account registrations (Zero-Friction Client Ingress);",
            "2. Decouples physical vehicle identification from direct personal phone numbers through cryptographically secure, permanent dynamic tokens (Privacy Preservation);",
            "3. Dispatches structured, actionable parking notifications with sub-second latency across real-time web and external instant messaging channels such as Telegram (Real-Time Responsiveness);",
            "4. Enables two-way interactive status progression (e.g., Pending → Responding → Delayed → Resolved) with cryptographic verification and idempotent state management (Deterministic Workflow); and",
            "5. Provides institutional administrators with spatial and temporal telemetry to analyze parking bottleneck patterns and optimize campus traffic management (Analytical Governance)."
        ]
    },
    {
        "id": "ch7_proposed_solution",
        "number": "7.0",
        "title": "Proposed Solution and System Workflow",
        "figure": "diagram_2_qr_workflow.png",
        "figure_caption": "Figure 2: End-to-End ParkLink QR Scanning and Resolution Workflow — Detailed operational lifecycle from owner vehicle enrollment to physical camera scan, dynamic profile resolution, and real-time resolution.",
        "paragraphs": [
            "To solve the formulated problem, ParkLink implements an integrated cloud platform that bridges physical vehicle stickers with modern web applications and messaging APIs. The complete system operates across a 13-stage deterministic operational workflow:",
            "Stage 1 — User Authentication & Profile Provisioning: The vehicle owner accesses the ParkLink web application and signs up using secure credentials managed via Supabase Auth (utilizing salted bcrypt hashing and secure JWT session cookies).",
            "Stage 2 — Vehicle Registration & Metadata Specification: The authenticated owner registers their vehicle by entering the registration plate number (e.g., 'OD 02 AB 1234'), vehicle brand, model, vehicle category (Car, Motorcycle, Commercial), primary parking bay location, and custom notes.",
            "Stage 3 — Cryptographic Token Generation: The system automatically generates a unique, cryptographically random, opaque alphanumeric token (e.g., 'wtuj2r4LVY') using cryptographically secure pseudorandom number generators (CSPRNG). This token is persistently mapped to the vehicle record in PostgreSQL.",
            "Stage 4 — Dynamic QR Sticker Compilation: The application encodes a permanent, canonical vehicle profile URL (e.g., 'https://parklink-dusky.vercel.app/v/wtuj2r4LVY') into a high-density QR code (ISO/IEC 18004 standard) utilizing error correction level M. The owner can select from five designer templates (Minimal B&W, ParkLink Branded, Dark Premium, Motorcycle Compact, Print-Friendly) and export a 300-DPI sticker in SVG, PNG, or PDF formats.",
            "Stage 5 — Physical Sticker Affixation: The vehicle owner prints and affixes the weatherproof QR sticker to their vehicle windshield, corner window, or bike chassis.",
            "Stage 6 — Visitor Camera Ingress: When a vehicle causes an obstruction, a blocked motorist points their standard smartphone camera (iOS Camera or Android Google Lens) at the QR code. The native OS camera prompt launches the permanent URL directly in the mobile browser with zero app installation.",
            "Stage 7 — Edge-Rendered Dynamic Profile Resolution: Next.js edge runtime resolves the opaque token against the database, retrieving the published vehicle identity (Make, Model, Registration) while strictly redacting sensitive owner identifiers, telephone numbers, and internal database primary keys.",
            "Stage 8 — Structured Parking Alert Selection: The visitor is presented with an intuitive, 1-tap alert interface offering standardized incident categories: 'Vehicle is blocking my car', 'Vehicle headlights are ON', 'Vehicle window is open', 'Flat tyre / Leak detected', or a custom emergency message.",
            "Stage 9 — Transactional Alert Ingestion: Upon submission, the Next.js API layer validates the payload schema using Zod, enforces rate limiting, and transactionally persists the alert record in PostgreSQL with status 'pending' and an ISO 8601 timestamp.",
            "Stage 10 — Dual-Channel Push Dispatch: The system retrieves the owner's configured notification channels. If Telegram is connected, an event-driven payload is dispatched via the Telegram Bot API with formatted HTML text and an interactive Inline Keyboard containing actionable response buttons ('🚗 I'm coming', '⏳ Need 5 min', '✅ Vehicle moved'). Concurrently, in-app notifications are staged.",
            "Stage 11 — Interactive Owner Response: The vehicle owner receives the push notification on their phone. Tapping an inline button instantly dispatches a Telegram callback query to ParkLink's secure webhook endpoint (/api/telegram/webhook).",
            "Stage 12 — Cryptographic Webhook Verification & Idempotent Update: The webhook handler verifies the secret HMAC token header (X-Telegram-Bot-Api-Secret-Token), verifies that the callback originates from the legitimate owner, checks the alert status to prevent reopening resolved incidents, idempotently transitions the status to 'owner_responding' or 'resolved', answers the Telegram callback query, and updates the Telegram message UI.",
            "Stage 13 — Live WebSocket Broadcast: Supabase Realtime detects the database UPDATE event via PostgreSQL Change Data Capture (CDC) and immediately broadcasts the updated status over WebSockets to the visitor's open browser session, dynamically displaying 'Owner is on their way!' without requiring a manual page refresh."
        ]
    },
    {
        "id": "ch8_academic_relevance",
        "number": "8.0",
        "title": "Academic Relevance to Computer Science and Engineering",
        "paragraphs": [
            "A primary requirement for a B.Tech capstone project is demonstrating mastery over foundational and modern Computer Science and Engineering subjects. ParkLink provides rigorous practical application across seven major academic disciplines:",
            "1. Relational Database Management Systems (DBMS):",
            "ParkLink employs PostgreSQL 15 as its relational backbone. Students design normalized relational schemas (3NF) governing users, vehicles, qr_tokens, parking_alerts, telegram_connections, and audit_delivery_logs. Foreign key constraints enforce referential integrity with cascading rules. To ensure security at the database tier, advanced PostgreSQL Row Level Security (RLS) policies are written to ensure users can only query and mutate their own vehicular data, preventing lateral unauthorized data access even if application-level logic were compromised.",
            "2. Software Engineering and System Architecture:",
            "The project strictly adheres to modern software engineering lifecycle methodologies. System requirements were systematically captured in an IEEE 830-compliant Software Requirements Specification (SRS). Architectural decomposition separates concerns across client presentation, serverless API execution, data persistence, and external gateways. Version control discipline is maintained via GitHub with feature-branch workflows, semantic commits, automated linting, and continuous integration testing.",
            "3. Computer Networks and Distributed Web Protocols:",
            "ParkLink exercises deep networking principles: HTTP/2 and HTTPS communication with TLS 1.3 encryption, RESTful API design with idempotent HTTP verbs, reverse-proxy edge routing, DNS Anycast resolution, and persistent full-duplex WebSockets for real-time synchronization between server and mobile clients.",
            "4. Cloud Computing and Serverless Infrastructure:",
            "The entire platform is architected around modern cloud-native design patterns. Next.js applications are deployed on Vercel's global edge network, while the backend database and authentication engines utilize Supabase's managed PostgreSQL infrastructure. The team gains practical exposure to serverless cold-start mitigation, microservice API boundaries, and distributed event-driven execution.",
            "5. Information Security and Applied Cryptography:",
            "Security is integrated at every architectural tier: cryptographically secure random token generation for public QR identifiers, salted bcrypt password hashing, JSON Web Token (JWT) session handling, Cross-Site Scripting (XSS) prevention, SQL injection defense via parameterized queries, API rate limiting to thwart Denial of Service (DoS) attacks, and HMAC secret token validation on public webhooks.",
            "6. Data Analytics, Telemetry, and Spatial Reporting:",
            "ParkLink aggregates operational telemetry across parking incident submissions, response latencies, and resolution rates. By analyzing temporal spikes (e.g., 9:00 AM rush hour versus 5:00 PM departures) and spatial zone clusters (e.g., Campus Zone A vs. Zone C), the platform provides institutional stakeholders with actionable business intelligence to optimize parking spot allocations.",
            "7. Human-Computer Interaction (HCI) and Usability Engineering:",
            "Designing an interface for distressed users standing in outdoor parking environments under harsh sunlight demands strict adherence to HCI heuristics. The public scanning portal features high-contrast typography, large touch targets (exceeding Apple's 44x44pt Human Interface Guidelines), minimal cognitive load, zero mandatory typing for standard alerts, and instant visual state feedback."
        ]
    },
    {
        "id": "ch9_technical_architecture",
        "number": "9.0",
        "title": "System Architecture and Technology Stack",
        "figure": "diagram_3_system_architecture.png",
        "figure_caption": "Figure 3: ParkLink End-to-End System Architecture — Multi-tier cloud deployment topology connecting client interfaces, Next.js server runtime, Supabase BaaS, and Telegram Bot Gateway.",
        "table": {
            "title": "Table 1: ParkLink Production Technology Stack Specifications",
            "headers": ["Architecture Tier", "Technology Selected", "Version / Spec", "Engineering Justification"],
            "rows": [
                ["Frontend Framework", "Next.js (App Router)", "15.0+", "Server-Side Rendering (SSR) for fast mobile QR loads, optimized React 19 server components."],
                ["Programming Language", "TypeScript", "5.0+", "Strict compile-time static type safety across database schemas, API payloads, and UI props."],
                ["Styling & UI Library", "Tailwind CSS + shadcn/ui", "v4.0 / Radix UI", "Utility-first design system ensuring mobile responsiveness, accessible primitives, and consistent themes."],
                ["Database Management", "PostgreSQL", "15.x", "Enterprise-grade ACID compliance, complex relational integrity, JSONB support, and Row-Level Security."],
                ["Cloud Backend / BaaS", "Supabase", "Managed Cloud", "Unified backend providing managed PostgreSQL, automated REST APIs, and connection pooling."],
                ["User Authentication", "Supabase Auth", "JWT / Bcrypt", "Secure session handling, encrypted bearer tokens, OAuth social integration, and role-based access."],
                ["Real-Time Streaming", "Supabase Realtime", "PostgreSQL CDC", "Full-duplex WebSocket streaming capturing database mutations and updating client viewports without reloads."],
                ["Serverless Compute", "Vercel Edge Functions", "V8 Engine", "Global low-latency execution of API routes, webhook handlers, and token resolution logic."],
                ["QR Encoding Engine", "qrcode (Node.js)", "v1.5+", "Standards-compliant ISO/IEC 18004 dynamic QR matrix generation with configurable error correction."],
                ["Messaging Gateway", "Telegram Bot API", "Official Bot API", "Instant zero-cost push notifications with interactive inline keyboard buttons and verified webhook callbacks."],
                ["Schema Validation", "Zod", "v3.23+", "Runtime schema validation guaranteeing incoming HTTP payloads match strict engineering contracts."],
                ["Automated Testing", "Vitest + Playwright + k6", "Latest LTS", "Unit testing, headless browser end-to-end testing, and distributed stress/load testing."]
            ]
        },
        "paragraphs": [
            "The system architecture of ParkLink is designed to maximize reliability, maintain sub-second response latencies, and enforce strict security boundaries. As illustrated in Figure 3, the architecture is partitioned into five distinct operational tiers:",
            "Tier 1: Client Ingress Tier: Comprises two distinct user experiences: (a) the public, zero-install mobile scanning interface (/v/[token]) optimized for mobile Safari, Chrome, and Android webviews; and (b) the authenticated desktop/mobile Owner and Administrator Management Dashboard (/dashboard and /admin) built with modular React components.",
            "Tier 2: Edge Routing and Application Tier: Powered by Next.js 15 App Router deployed across Vercel's global edge network. Incoming HTTP requests pass through edge middleware for SSL termination, request header sanitation, and Zod schema validation. Dynamic route handlers execute business logic, manage session cookies, and interact with backend data services.",
            "Tier 3: Backend-as-a-Service (BaaS) and Persistence Tier: Hosted on Supabase managed infrastructure. The core database is a relational PostgreSQL instance executing Row-Level Security policies. Changes in parking alert rows are monitored by PostgreSQL's Write-Ahead Log (WAL) replication engine, which feeds Supabase Realtime to broadcast WebSocket events to active client listeners.",
            "Tier 4: Asynchronous Notification Gateway Tier: Bridges the cloud application with the official Telegram Bot API (@MyParkLinkAlertbot). Outbound alerts are dispatched via secure HTTPS POST requests, while inbound owner responses are received through an encrypted webhook endpoint (/api/telegram/webhook) protected by secret token verification.",
            "Figure 4 further illustrates the asynchronous interaction flow between the scanning visitor and the vehicle owner across these architectural tiers."
        ],
        "figure_second": "diagram_4_user_interaction_flow.png",
        "figure_second_caption": "Figure 4: Dual-Actor User Interaction Flowchart — Asynchronous workflow contrasting visitor actions with owner resolution feedback."
    },
    {
        "id": "ch10_core_modules",
        "number": "10.0",
        "title": "Core Engineering Modules and Implementation",
        "figure": "diagram_7_module_architecture.png",
        "figure_caption": "Figure 7: Seven Core Engineering Modules of ParkLink — Modular decomposition of application subsystems across identity, communication, alerts, messaging, analytics, administration, and governance.",
        "paragraphs": [
            "The ParkLink codebase is systematically architected into seven cohesive, decoupled engineering modules:",
            "Module 1: Dynamic Vehicle Identity Management: Responsible for vehicle registration, updating vehicle attributes, managing multi-vehicle portfolios per user, and generating opaque 10-character cryptorandom tokens. It decouples the physical QR sticker from static vehicle data; if an owner updates their license plate, parking bay, or phone preferences, the existing QR sticker remains 100% valid. It also features a Token Rotation action allowing owners to invalidate compromised or lost stickers with a single click.",
            "Module 2: Privacy-Aware Communication Relay: Provides anonymous messaging capabilities between visitors and vehicle owners. Visitors can transmit text messages regarding parking issues or general inquiries without viewing the owner's phone number. The module filters malicious inputs, limits message lengths, and stages messages in the owner's dashboard.",
            "Module 3: Parking Alert Management: Manages the core parking incident workflow. Visitors can choose from standardized incident categories with 1-click submission. The alert engine enforces a deterministic state machine: pending → owner_responding → delayed → resolved / cancelled. Figure 5 illustrates the formal state transitions governing this module.",
            "Module 4: Telegram Notification Gateway: Provides deep integration with the Telegram Bot platform. Owners link their Telegram account using short-lived cryptographically signed deep-link tokens (t.me/MyParkLinkAlertbot?start=[TOKEN]). Alerts dispatched to Telegram include rich formatted details and inline keyboard buttons. Tapping an action triggers a webhook callback verified via HMAC secret headers, enabling sub-second status updates as depicted in Figure 6.",
            "Module 5: Parking Incident Analytics and Telemetry: Aggregates historical incident data to produce visual intelligence: total scans, incident resolution rates, average owner response times, peak incident hours, and parking zone bottlenecks.",
            "Module 6: Multi-Tenant Institutional Campus Administration: Designed for university and commercial fleet management. Administrators can oversee registered vehicles, monitor parking zones, inspect delivery logs, and generate batch QR codes via CSV upload.",
            "Module 7: Security, Authentication, and Governance: Houses security policies, including Supabase RLS definitions, bcrypt authentication, audit history logging, and API rate limiting."
        ],
        "figure_second": "diagram_5_alert_lifecycle.png",
        "figure_second_caption": "Figure 5: Parking Alert State Machine Lifecycle — Deterministic state progression with transition triggers and guard conditions.",
        "figure_third": "diagram_6_telegram_flow.png",
        "figure_third_caption": "Figure 6: Telegram Webhook and Callback Verification Pipeline — Secure cryptographic validation and real-time state synchronization."
    },
    {
        "id": "ch11_research_objectives",
        "number": "11.0",
        "title": "Research Objectives and Formulated Questions",
        "paragraphs": [
            "To ground the project in formal academic rigor, our team has formulated clear research objectives and scientific questions to guide system development and experimental evaluation:",
            "Primary Research Objective:",
            "To design, develop, and empirically evaluate a cloud-based, privacy-preserving smart vehicle communication platform that enables real-time resolution of parking obstructions through dynamic QR identification and multi-channel interactive notifications.",
            "Specific Engineering Objectives:",
            "1. Develop an opaque, permanent dynamic QR token mechanism that decouples physical vehicle tags from underlying database records and prevents personal contact exposure.",
            "2. Implement a sub-second event-driven notification pipeline combining WebSocket Change Data Capture and external Telegram Bot webhooks with interactive action callbacks.",
            "3. Construct a deterministic, idempotent finite state machine to manage parking alert lifecycles and eliminate race conditions or unauthorized status mutations.",
            "4. Enforce strict database-level access controls using PostgreSQL Row Level Security (RLS) to ensure absolute tenant isolation and zero lateral data leaks.",
            "5. Design an intuitive, accessible, mobile-first user interface evaluated against standardized usability metrics (System Usability Scale ≥ 80).",
            "6. Conduct empirical performance, load, and security benchmarking under simulated peak campus traffic conditions using distributed load testing tools (k6).",
            "Formulated Research Questions (RQs):",
            "RQ1 (Privacy Efficacy): How effectively does an opaque token-based dynamic QR proxy eliminate personal contact exposure compared to traditional windshield contact slips without diminishing communication success rates?",
            "RQ2 (Dispatch and Resolution Latency): What is the end-to-end latency distribution (p50, p90, p99) from visitor alert submission to owner push notification receipt and subsequent resolution across cloud-hosted infrastructure?",
            "RQ3 (System Scalability and Concurrency): How does system response latency, error rate, and throughput behave when subjected to simulated concurrent traffic loads ranging from 50 to 500 simultaneous virtual users?",
            "RQ4 (State Machine Determinism): Does the cryptographic HMAC webhook callback architecture guarantee idempotent state transitions and prevent replay attacks or unauthorized alert resolutions under concurrent callback bursts?",
            "RQ5 (Campus Spatial Telemetry): Can aggregated parking incident telemetry identify localized spatial bottlenecks and peak temporal windows to assist campus security in proactive traffic management?"
        ]
    },
    {
        "id": "ch12_research_methodology",
        "number": "12.0",
        "title": "Research Methodology and Evaluation Strategy",
        "figure": "diagram_8_research_methodology.png",
        "figure_caption": "Figure 8: Academic Research and Engineering Methodology Flowchart — Structured engineering phases from requirements synthesis to iterative development, empirical benchmarking, usability testing, and pilot evaluation.",
        "paragraphs": [
            "To rigorously answer the formulated research questions, the project employs a multi-tiered empirical evaluation methodology combining automated software testing, distributed performance profiling, security vulnerability auditing, usability surveys, and a planned campus pilot deployment.",
            "1. Functional Unit and Regression Testing: We utilize Vitest to execute automated unit test suites covering token generation, validation schemas, state machine transition rules, and webhook payload parsing. Playwright is employed for headless browser end-to-end testing, simulating complete user flows from QR scan to alert submission and resolution.",
            "2. Performance and Concurrency Benchmarking (k6): Distributed load testing is conducted using k6. Scenarios simulate baseline traffic (10 VUs), sustained campus rush traffic (100 VUs), and peak burst traffic (500 VUs) targeting key endpoints: GET /v/[token], POST /api/parking-alerts, and POST /api/telegram/webhook. Metrics captured include HTTP request duration (p90, p95, p99), requests per second (RPS), and HTTP failure rates.",
            "3. Security Auditing and Threat Modeling: The system's threat surface is evaluated against the STRIDE model (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege). Automated tests attempt unauthorized RLS access, token enumeration attacks, rate-limit bypassing, and invalid HMAC webhook secret payloads.",
            "4. Usability Evaluation (System Usability Scale - SUS): A controlled usability evaluation will be conducted with 30 voluntary participants (students, faculty, and administrative staff). Participants will execute designated tasks (e.g., scanning a test QR code and submitting a 'blocking vehicle' alert). Task completion rates, task completion times, and SUS questionnaire scores will be collected.",
            "5. Proposed Controlled Campus Pilot Study: Subject to institutional approval from KIIT campus authorities, a controlled pilot deployment is planned involving 50 to 100 registered student and faculty vehicles across two or three designated campus parking lots over a 3-week observational window to capture real-world parking incidents and response dynamics."
        ],
        "table": {
            "title": "Table 2: Academic Evaluation Metrics and Experimental Methodology",
            "headers": ["Evaluation Dimension", "Metric / Target SLA", "Measurement Tool", "Research Significance"],
            "rows": [
                ["QR Profile Resolution Latency", "p95 < 250 ms", "k6 Load Tester / Edge Telemetry", "Ensures zero-friction mobile loading for distressed motorists in outdoor conditions."],
                ["Alert Dispatch Latency", "p95 < 500 ms", "Server Timestamp Delta Logging", "Measures processing speed from visitor submission to Telegram gateway queue."],
                ["Webhook Processing Throughput", "≥ 100 req/sec at < 1% error", "k6 Webhook Stress Harness", "Validates serverless capacity to handle simultaneous callback bursts."],
                ["Database Query Latency", "p95 < 25 ms", "PostgreSQL pg_stat_statements", "Confirms index optimization and efficient Row-Level Security query filtering."],
                ["Security Policy Isolation", "0 unauthorized read/write breaches", "Automated RLS Penetration Suite", "Verifies strict multi-tenant data confidentiality across user vehicle records."],
                ["Webhook Secret Verification", "100% rejection of unsigned payloads", "HMAC Tamper Injection Tests", "Guarantees callback integrity against spoofing and replay attacks."],
                ["System Usability Score (SUS)", "Target Score ≥ 80 / 100", "Standardized Brooke (1996) Survey", "Evaluates interface simplicity and intuitive design for diverse non-technical users."],
                ["Task Completion Time", "< 15 seconds to submit alert", "Usability Screen Recordings", "Validates rapid, low-friction emergency communication under stress."]
            ]
        }
    },
    {
        "id": "ch13_comparative_analysis",
        "number": "13.0",
        "title": "Comparative Analysis with Conventional Approaches",
        "table": {
            "title": "Table 3: Comprehensive Comparative Matrix — ParkLink vs. Conventional Parking Resolution Approaches",
            "headers": ["Evaluation Parameter", "Paper Windshield Note", "Native Mobile App", "IoT Parking Sensors", "Informal WhatsApp Group", "ParkLink Platform"],
            "rows": [
                ["App Installation Required?", "No", "Yes (App Store / Play Store)", "No (Hardware-based)", "Yes (WhatsApp)", "No (Zero-Install Web PWA)"],
                ["Owner Phone Number Exposed?", "Yes (Completely Public)", "Depends on App Architecture", "N/A (No owner link)", "Yes (Visible in Group)", "No (Decoupled & Encrypted)"],
                ["Visitor Account Required?", "No", "Yes (Mandatory Signup)", "No", "Yes (Must Join Group)", "No (Instant Anonymous Ingress)"],
                ["Real-Time Push Notifications?", "No (Manual Voice Call)", "Yes (In-App Push)", "No", "Yes (Group Ping)", "Yes (Instant Telegram Bot Push)"],
                ["Interactive 1-Tap Response?", "No", "Rarely Supported", "No", "No (Freeform Text)", "Yes (Telegram Inline Buttons)"],
                ["Live Scanner Status Feedback?", "No", "App-dependent", "No", "No", "Yes (WebSocket CDC Updates)"],
                ["Physical Hardware Cost", "Negligible (Paper Slip)", "None", "High ($200-$500 per bay)", "None", "Negligible (Durable QR Sticker)"],
                ["Campus Spatial Analytics?", "No", "Proprietary / Siloed", "Occupancy Only", "No", "Yes (Incident Telemetry Dashboard)"],
                ["Token Rotation on Leak?", "No (Must Discard Number)", "Requires Profile Reset", "N/A", "Must Leave Group", "Yes (1-Click Instant Rotation)"]
            ]
        },
        "paragraphs": [
            "A thorough comparative evaluation reveals that ParkLink occupies a unique and compelling technological niche. While traditional paper windshield slips are inexpensive and app-free, they utterly fail on privacy and interactivity. Conversely, specialized parking apps require mandatory app downloads and user signups, creating insurmountable adoption barriers for non-registered visitors. Expensive IoT sensor networks detect bay occupancy but possess no mechanism to communicate with vehicle drivers.",
            "ParkLink successfully synthesizes the frictionless simplicity of a physical paper slip with the sophisticated security, real-time dispatch, and analytical capabilities of modern cloud software."
        ]
    },
    {
        "id": "ch14_team_structure",
        "number": "14.0",
        "title": "Team Structure, Engineering Roles, and Task Matrix",
        "paragraphs": [
            "The execution of a complex, full-stack engineering capstone requires clear delegation of responsibilities, specialized functional roles, and disciplined collaborative integration. Our project team structure is organized across five engineering domains:",
            "Member 1 — Project Lead and System Architect:",
            "Responsible for overall system architecture, end-to-end technical coordination, deployment pipeline orchestration, database schema normalization, API integration contracts, and academic documentation leadership.",
            "Member 2 — Frontend and Product Design Engineer:",
            "Responsible for the user experience, mobile-first responsive interfaces, public QR scan portal (/v/[token]), owner dashboard components, vehicle management screens, and adherence to accessibility heuristics.",
            "Member 3 — Backend and Security Engineer:",
            "Responsible for Supabase PostgreSQL configuration, Row-Level Security (RLS) policy enforcement, authentication workflows, cryptographic token generation, API rate limiting, and security vulnerability auditing.",
            "Member 4 — Real-Time Systems and Integration Engineer:",
            "Responsible for the real-time event pipeline, Telegram Bot API integration, webhook callback routing, cryptographic HMAC verification, WebSocket subscriptions, and notification failure handling.",
            "Member 5 — Analytics, Quality Assurance, and Evaluation Engineer:",
            "Responsible for the telemetry analytics dashboard, automated testing suites (Vitest, Playwright, k6 load testing), usability survey instrumentation (SUS), empirical data analysis, and pilot coordination.",
            "Team Consolidation Plan (Four-Member Configuration):",
            "In the event of a four-member team structure, the Analytics and QA responsibilities will be seamlessly consolidated between the Project Lead (empirical benchmarking and analytics) and the Backend Engineer (automated test suites and load testing), preserving all core project deliverables."
        ],
        "table": {
            "title": "Table 4: Team Responsibility and Deliverables Assignment Matrix",
            "headers": ["Project Subsystem", "Primary Lead", "Secondary Support", "Core Deliverable Artifact"],
            "rows": [
                ["System Architecture & SRS", "Member 1 (Lead)", "All Members", "System Architecture Document & Project Specification"],
                ["Public Scan Portal UX", "Member 2 (Frontend)", "Member 1 (Lead)", "Responsive Next.js Client Interface (/v/[token])"],
                ["Owner Dashboard & UI", "Member 2 (Frontend)", "Member 3 (Backend)", "Comprehensive Management Portal & Sticker Customizer"],
                ["PostgreSQL Schemas & RLS", "Member 3 (Backend)", "Member 1 (Lead)", "Normalized 3NF Relational Model & SQL Security Policies"],
                ["Telegram Bot & Webhooks", "Member 4 (Real-Time)", "Member 3 (Backend)", "Telegram Bot Engine & HMAC Webhook Verification"],
                ["Realtime WebSocket CDC", "Member 4 (Real-Time)", "Member 2 (Frontend)", "Supabase Realtime Channel Synchronization"],
                ["Automated Test Suites", "Member 5 (QA/Analytics)", "Member 4 (Real-Time)", "Vitest Unit Tests & Playwright E2E Harness"],
                ["k6 Performance Testing", "Member 5 (QA/Analytics)", "Member 1 (Lead)", "Distributed Load Test Reports & Latency Benchmarks"],
                ["Usability Evaluation (SUS)", "Member 5 (QA/Analytics)", "Member 2 (Frontend)", "SUS Questionnaire Datasets & User Study Report"],
                ["Final Documentation & Viva", "Member 1 (Lead)", "All Members", "Major Project Report & Academic Presentation"]
            ]
        }
    },
    {
        "id": "ch15_practical_applications",
        "number": "15.0",
        "title": "Practical Applications and Future Scalability",
        "figure": "diagram_10_scalability_architecture.png",
        "figure_caption": "Figure 10: Multi-Campus Enterprise Scalability Architecture — Future enterprise expansion supporting multi-tenancy, edge caching, IoT barrier gates, and distributed message queues.",
        "paragraphs": [
            "While ParkLink is initially developed and piloted within the academic parking facilities of KIIT Deemed to be University, its architectural foundation is inherently modular, multi-tenant, and extensible across diverse commercial and public sectors:",
            "1. Educational and University Campuses: Multi-campus universities with extensive student, faculty, and visitor populations can implement ParkLink to streamline parking compliance, eliminate vehicle blockages outside academic auditoriums and hostels, and equip security patrols with rapid owner-lookup tools.",
            "2. Gated Residential Societies and Apartments: Residential complexes frequently suffer from guest vehicles blocking allocated resident slots. ParkLink allows residents to notify vehicle owners instantly without physical altercations or late-night intercom calls.",
            "3. Corporate IT Parks and Commercial Towers: Shared parking lots in multi-tenant corporate parks can leverage ParkLink for seamless vehicle coordination between employees of different firms.",
            "4. Healthcare Complexes and Hospitals: In emergency departments and hospital parking bays, blocked ambulances or doctor vehicles represent life-threatening emergencies. ParkLink guarantees instant, high-priority emergency notifications.",
            "Future Architectural Scalability Roadmap:",
            "As depicted in Figure 10, the platform is architected to scale into an enterprise multi-tenant SaaS ecosystem through future technical expansions:",
            "• Distributed Message Queuing: Introduction of Redis-backed message queues (BullMQ / Celery) to decouple notification ingestion from third-party gateway dispatch during peak traffic surges.",
            "• Multi-Channel Gateway Redundancy: Expansion beyond Telegram to incorporate WhatsApp Business API, SMS fallback gateways (Twilio / AWS SNS), and push notifications via native Web Push standards.",
            "• Automated Number Plate Recognition (ANPR) Integration: Interfacing campus CCTV cameras with optical character recognition (OCR) models to correlate incoming vehicle license plates with registered ParkLink tokens.",
            "• Smart IoT Barrier Gate Webhooks: Integrating physical parking barrier arm controllers via MQTT or secure HTTP webhooks to automate gate opening for verified, registered vehicles."
        ]
    },
    {
        "id": "ch16_product_philosophy",
        "number": "16.0",
        "title": "Engineering Philosophy: Building a Product vs. an Academic Exercise",
        "callout": "Guiding Philosophy: Software engineering is not merely writing code that compiles; it is crafting reliable, maintainable, secure, and empathetic software that solves human problems under real-world conditions.",
        "paragraphs": [
            "A recurring limitation of undergraduate engineering projects is their tendency to exist purely as disposable prototypes—applications developed hastily to pass a single evaluation demonstration, riddled with hardcoded credentials, unhandled edge cases, and zero attention to security, user empathy, or operational longevity.",
            "Our team rejected this disposable approach from day one. We approached ParkLink with the mindset of building a production-ready software product. This philosophical commitment manifested in several concrete engineering decisions:",
            "1. Designing for Real User Ergonomics: We prioritized the experience of a stressed individual standing in a parking lot. This meant zero app downloads, minimal bandwidth overhead (< 250KB page weight), large tactile tap buttons, and instant visual confirmation.",
            "2. Production Security Standards: Rather than using mock authentication or unprotected database tables, we implemented production-grade bcrypt hashing, strict JWT session cookies, Row-Level Security, and cryptographic webhook signature verification.",
            "3. Comprehensive Error and Failure Handling: We accounted for external failure modes: What happens if Telegram's API is temporarily unavailable? The system records a failure log and preserves the notification in the owner's web dashboard. What if an owner taps a button on an already-resolved alert? The state machine rejects the callback idempotently.",
            "4. Maintainability and Clean Codebase: The entire project is authored in strict TypeScript with modular component architecture, comprehensive docstrings, environment variable separation, and automated regression testing.",
            "By treating ParkLink as a genuine software product, our team acquires authentic industry-grade software engineering competencies that bridge undergraduate academic theory with professional technology practice."
        ]
    },
    {
        "id": "ch17_expected_outcomes",
        "number": "17.0",
        "title": "Expected Outcomes and Deliverables Matrix",
        "paragraphs": [
            "Upon completion of the 8th-semester major project, our team will deliver twelve distinct, rigorously evaluated engineering deliverables categorized across software, infrastructure, empirical datasets, and documentation:",
            "Category A: Software Engineering Artifacts:",
            "1. Production-Ready Next.js Web Application: Fully responsive client application featuring visitor scan portal (/v/[token]), authenticated owner dashboard, QR sticker designer, and administrative consoles.",
            "2. Dynamic QR Generation and Token Engine: High-performance QR compilation module producing vector SVG and high-resolution PNG stickers across five distinct visual templates.",
            "3. Interactive Telegram Notification Bot: Deployed Telegram Bot (@MyParkLinkAlertbot) supporting secure deep-link account binding, inline interactive push notifications, and webhook callback routing.",
            "Category B: Infrastructure and Security Artifacts:",
            "4. Normalized Relational Database Schemas: Production PostgreSQL database schema with foreign key constraints, indexing, and Row-Level Security policies.",
            "5. Secure Serverless API and Webhook Engine: Hardened REST API routes with runtime Zod schema validation, HMAC signature verification, and rate limiting.",
            "6. Real-Time WebSocket Synchronization Pipeline: Full-duplex Supabase Realtime CDC channel updating client viewports without page refreshes.",
            "Category C: Empirical Benchmarks and Datasets:",
            "7. Distributed Performance and Load Test Suite: Comprehensive k6 load test scripts and benchmark reports evaluating latency distributions (p50, p90, p99) under simulated traffic.",
            "8. Automated Regression and End-to-End Test Suite: Vitest unit tests and Playwright headless browser E2E test suites with high code coverage.",
            "9. Usability Evaluation Dataset: Standardized System Usability Scale (SUS) survey data and task completion metrics collected from 30 test participants.",
            "10. Campus Pilot Deployment Report: Experimental findings and operational telemetry from the proposed controlled campus parking pilot.",
            "Category D: Academic Documentation:",
            "11. Comprehensive Major Project Thesis: Complete, publication-quality academic report adhering to university guidelines.",
            "12. Project Demonstration and Defense Presentation: Technical slide deck and live demonstration sandbox showcasing end-to-end functionality."
        ]
    },
    {
        "id": "ch18_development_roadmap",
        "number": "18.0",
        "title": "Development Roadmap and Milestone Schedule",
        "figure": "diagram_9_timeline_roadmap.png",
        "figure_caption": "Figure 9: Proposed 16-Week Major Project Development Roadmap — Structured academic Gantt chart covering problem formulation, core development, testing, pilot deployment, and final defense.",
        "paragraphs": [
            "The project is structured across a disciplined 16-week execution timeline mapped to the 8th-semester academic calendar of KIIT School of Computer Engineering. The development schedule incorporates four critical academic review checkpoints:",
            "Weeks 1 to 2: Problem Formulation, Requirements Engineering, and SRS Approval: Finalization of functional and non-functional requirements, literature review of vehicular communication systems, and guide sign-off on the formal Software Requirements Specification (Checkpoint 1).",
            "Weeks 3 to 5: Database Architecture, Security Modeling, and Core Identity: Relational schema normalization in PostgreSQL, implementation of Row-Level Security (RLS) policies, authentication workflows, and token generation algorithms.",
            "Weeks 6 to 8: Frontend Client Development and Public Scanning Portal: Implementation of Next.js 15 App Router architecture, responsive UI components, dynamic QR profile resolution, and Mid-Semester Progress Review (Checkpoint 2).",
            "Weeks 9 to 11: Real-Time Event Pipeline and Telegram Bot Gateway: Integration of Telegram Bot API, interactive inline keyboard callbacks, HMAC webhook verification, and Supabase Realtime WebSocket streaming.",
            "Weeks 12 to 13: Rigorous Testing, Security Auditing, and Load Benchmarking: Execution of automated Vitest unit tests, Playwright end-to-end journeys, security vulnerability audits, and k6 distributed load testing.",
            "Weeks 14 to 15: Controlled Campus Pilot and Usability Evaluation: Deployment of pilot QR tags across 50-100 test vehicles in designated campus parking zones, administration of SUS usability questionnaires, and Pilot Evaluation Review (Checkpoint 3).",
            "Week 16: Final Thesis Compilation, Demonstration Sandbox, and Viva Voce: Completion of academic project documentation, technical artifact archiving, and final department project defense (Checkpoint 4)."
        ]
    },
    {
        "id": "ch19_conclusion",
        "number": "19.0",
        "title": "Conclusion and Major Project Justification",
        "paragraphs": [
            "This project justification document has established a comprehensive, academically sound, and technically rigorous case for selecting ParkLink as our 8th-semester B.Tech Computer Science and Engineering major project at KIIT Deemed to be University, Bhubaneswar.",
            "ParkLink represents the ideal convergence of real-world necessity, academic breadth, and software engineering rigor. By transforming the widespread, daily frustration of obstructed vehicles into a seamless, privacy-preserving digital communication workflow, the platform delivers genuine social and institutional value.",
            "Technically, the project transcends the superficial boundaries of basic web demos. It challenges our team to master and integrate complex, industry-relevant technologies: relational database architecture with Row-Level Security, server-rendered edge computing, full-duplex WebSocket data streaming, asynchronous messaging gateways, cryptographic webhook verification, and empirical load benchmarking.",
            "Furthermore, ParkLink establishes a compelling foundation for future academic publication and commercial SaaS entrepreneurship, offering immediate utility across university campuses, residential complexes, and commercial tech corridors.",
            "Our team concludes with this defining declaration:",
            "We chose ParkLink because we wanted our final-year project to be more than an academic submission. We wanted to engineer a practical solution to a problem people experience every day, apply the knowledge we have gained throughout our Computer Science and Engineering journey, and build a platform with the potential to create value beyond the university environment."
        ]
    },
    {
        "id": "ch20_references",
        "number": "20.0",
        "title": "References and Institutional Project Information",
        "paragraphs": [
            "1. Formal References (IEEE Academic Citation Format):",
            "[1] ISO/IEC, 'Information technology — Automatic identification and data capture techniques — QR Code bar code symbology specification,' ISO/IEC 18004:2015, Feb. 2015.",
            "[2] D. Hardt, Ed., 'The OAuth 2.0 Authorization Framework,' RFC 6749, Internet Engineering Task Force (IETF), Oct. 2012.",
            "[3] M. Jones, J. Bradley, and N. Sakimura, 'JSON Web Token (JWT),' RFC 7519, Internet Engineering Task Force (IETF), May 2015.",
            "[4] PostgreSQL Global Development Group, 'PostgreSQL 15.0 Documentation: Row Security Policies and Write-Ahead Logging,' PostgreSQL Documentation, 2023. [Online]. Available: https://www.postgresql.org/docs/15/",
            "[5] Vercel Inc., 'Next.js App Router Architecture and Edge Serverless Runtime Specification,' Vercel Documentation, 2024. [Online]. Available: https://nextjs.org/docs",
            "[6] OWASP Foundation, 'Application Security Verification Standard 4.0 (ASVS): Access Control and Input Validation,' Open Web Application Security Project, 2021.",
            "[7] P. A. Grassi, M. E. Garcia, and J. L. Fenton, 'Digital Identity Guidelines: Authentication and Lifecycle Management,' NIST Special Publication 800-63B, National Institute of Standards and Technology, 2020.",
            "[8] J. Brooke, 'SUS: A 'Quick and Dirty' Usability Scale,' in Usability Evaluation in Industry, P. W. Jordan, B. Thomas, B. A. Weerdmeester, and I. L. McClelland, Eds. London, U.K.: Taylor & Francis, 1996, pp. 189-194.",
            "[9] Telegram Messenger Inc., 'Telegram Bot API Specification: Inline Keyboards and Webhook Security,' Telegram Core Documentation, 2024. [Online]. Available: https://core.telegram.org/bots/api",
            "[10] Grafana Labs, 'k6 Load Testing: High-Performance Distributed Concurrency Benchmarking,' Grafana Documentation, 2024. [Online]. Available: https://k6.io/docs/",
            "2. Institutional Project and Guide Information Placeholders:",
            "Project Title: ParkLink — Smart Vehicle Communication and Parking Assistance Platform",
            "Institutional Affiliation: School of Computer Engineering, KIIT Deemed to be University, Bhubaneswar, Odisha, India",
            "Project Guide / Faculty Supervisor: [Faculty Guide Name], [Designation], School of Computer Engineering, KIIT",
            "Student Team Members (8th Semester B.Tech CSE):",
            "• Member 1 (Project Lead & System Architect): [Student Name 1] — Roll No: [Roll Number 1]",
            "• Member 2 (Frontend & Product Engineer): [Student Name 2] — Roll No: [Roll Number 2]",
            "• Member 3 (Backend & Security Engineer): [Student Name 3] — Roll No: [Roll Number 3]",
            "• Member 4 (Real-Time Systems Engineer): [Student Name 4] — Roll No: [Roll Number 4]",
            "• Member 5 (Analytics & QA Engineer): [Student Name 5] — Roll No: [Roll Number 5]",
            "Academic Year: 2026 – 2027 | Degree: B.Tech in Computer Science and Engineering"
        ]
    }
]

print("Loaded complete academic content definitions for all 20 chapters.")
