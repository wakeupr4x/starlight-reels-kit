---
product_id: starlight_propel_ai_sales_agent
product_name: Propel AI Sales Agent
brand: Starlight Tech Services
category: AI Sales Automation
sub_category: Conversational AI, Agentic Sales Orchestration, Lead Management, Security & Access Governance
industry_focus: Real Estate Developers, Builders, Property Sales Organisations
document_type: Product Knowledge Base
document_purpose: Source of truth for AI Reels Kit and other content-generation agents
version: 1.1
status: Product capability reference
---

# Propel AI Sales Agent

## 1. Product Identity

**Product name:** Propel AI Sales Agent  
**Short name:** Propel  
**Product category:** AI Sales Automation  
**Product owner / provider:** Starlight Tech Services Private Limited  
**Primary market focus:** Real estate developers, builders and property sales organisations  
**Primary channels:** WhatsApp Business and website  
**Core proposition:** An AI-powered sales engagement platform that helps businesses respond to prospects, understand buying intent, recommend relevant offerings, qualify leads, coordinate sales actions and keep human sales teams informed.

### One-line description

Propel AI Sales Agent turns digital enquiries into guided, personalised sales conversations—connecting approved business knowledge, AI agents, customer engagement channels and CRM workflows.

### Short marketing description

A digital sales agent that engages prospects around the clock, answers questions using approved business information, understands what they are looking for, recommends relevant properties, captures and qualifies leads, coordinates next steps and hands conversations to the right sales representative.

### Positioning statement

Propel is more than a website chatbot. It combines conversational AI, a governed knowledge base, agentic workflows, lead management, channel integrations and human sales collaboration to support the prospect journey from first enquiry to sales-team engagement.

---

## 2. Core Value Proposition

Propel is designed to address common gaps in digital property sales:

- Enquiries arrive from multiple portals, advertisements, websites and messaging channels, creating fragmented lead records.
- Prospects may wait for basic information such as project details, property specifications, brochures, pricing or availability.
- Sales teams spend time answering repetitive questions and manually collecting prospect requirements.
- Follow-ups can be delayed when a prospect interacts with an advertisement or property listing.
- Duplicate enquiries can lead to repetitive communication and disconnected sales histories.
- Sales representatives may receive a lead without enough context about the prospect's preferences or previous interactions.
- Prospects may enquire outside normal business hours, when sales teams are unavailable.
- Property experiences such as 3D tours, 360-degree views and project microsites may sit separately from the sales conversation.
- Managers may lack a consolidated view of engagement, lead quality, handoffs and site-visit interest.

**The product's intended outcome:** Make prospect engagement more responsive, contextual, coordinated and measurable while keeping the sales team involved where human judgement or intervention is needed.

---

## 3. Product Architecture & Capability Pillars

Propel brings together the following capability pillars:

1. **Centralised Content & Knowledge Management** — a governed source of approved business, project and property information.
2. **LLM & Retrieval-Augmented Generation (RAG)** — contextual responses grounded in approved knowledge sources.
3. **Agentic AI & Sales Orchestration** — AI agents that interpret intent and execute predefined actions within agreed rules.
4. **Omnichannel Conversational Engagement** — conversational access through WhatsApp Business and website experiences.
5. **CRM & Third-Party Integrations** — synchronisation with CRM platforms and supported lead-acquisition channels.
6. **Lead Intelligence & Personalisation** — prospect identification, qualification, property matching and context management.
7. **Sales Workflow Automation** — follow-ups, callbacks, human handoffs and site-visit coordination.
8. **Immersive Property Discovery** — integration with supported microsites, private 3D experiences, 360-degree viewing and property media.
9. **Analytics & Continuous Improvement** — visibility into engagement, conversion journeys, query performance and knowledge gaps.
10. **Security, Privacy & Access Governance** — protection of customer and business information through role-based permissions, controlled data access, AI retrieval restrictions, secure integrations and auditability.

These are product capability areas. The exact modules enabled in an implementation may vary by customer requirements, available data, integrations, permissions and agreed scope.

---

## 4. Detailed Feature & Capability Catalogue

### 4.1 Centralised Content Management & Content Governance

**Purpose:** Maintain a central, controlled repository of the approved information used by the AI Sales Agent.

**Capabilities:**
- Central repository for project information, property details, specifications, configurations and amenities.
- Management of pricing, offers, location highlights and frequently asked questions.
- Storage and management of approved brochures, PDFs, images, videos and other sales collateral.
- Website content ingestion through approved URLs and authorised website sources.
- Text-based business information management.
- Categorised media library for project-wise and content-type organisation.
- Content ingestion, processing, indexing and retrieval management.
- Knowledge-base updates when approved information changes.
- Project information and pricing management, including effective-dated pricing where configured.
- Administrative dashboard for managing content, projects, information and relevant workflows.
- Secure authentication, user roles and role-based access permissions.
- User and administrative audit records.

**Content angles:** One approved knowledge hub; consistent sales information; controlled content updates; project-wise knowledge; reducing dependence on scattered documents and manual answers.

### 4.2 LLM & RAG-Based Conversational AI

**Purpose:** Generate contextual responses to prospect enquiries using relevant, approved business information.

**Capabilities:**
- Large Language Model (LLM)-based conversational response generation.
- Retrieval-Augmented Generation (RAG) to retrieve relevant information from the approved knowledge base.
- Retrieval from approved PDFs, website URLs and text-based business information.
- Context-aware responses that use the prospect's conversation and relevant retrieved content.
- Response citations or references to retrieved knowledge where supported.
- Knowledge validation against approved datasets.
- Response validation against a defined set of business-approved test questions.
- Responses grounded in available and approved business information.

**Content angles:** Answers informed by business knowledge; more than generic AI responses; approved information powering conversations; conversational access to complex project information.

**Important distinction:** LLM and RAG provide the conversational and knowledge-retrieval foundation. They do not, by themselves, guarantee that every external action, CRM update, follow-up or business workflow is automated. Those require separately configured integrations and agentic workflows.

### 4.3 Agentic AI & Intelligent Sales Orchestration

**Purpose:** Enable AI agents to interpret prospect requirements and carry out predefined sales actions across integrated systems.

**Capabilities:**
- Understand prospect intent and interpret individual requirements.
- Use conversation context to determine relevant next steps.
- Contextual decision-making within configured business rules.
- Execute predefined actions across connected systems.
- Support property matching, information retrieval, lead qualification and guided sales workflows.
- Apply response guardrails and restrictions.
- Use fallback handling when an answer is unavailable, unsupported or uncertain.
- Escalate to a human representative when intervention is required.
- Apply agreed safeguards for critical information such as project identification and pricing.
- Handle defined restricted-query scenarios.

**Content angles:** From answering to taking action; AI that can guide a sales journey; intent-aware workflows; controlled automation with guardrails; human escalation when needed.

**Boundary:** Agents operate only within configured business rules, access permissions, available integrations and predefined action boundaries.

### 4.4 WhatsApp & Website Conversational Deployment

**Purpose:** Make the AI Sales Agent accessible through the primary digital channels used by prospects.

**Capabilities:**
- Deployment across WhatsApp Business and website channels.
- Branded website chatbot widget.
- Website-based conversations powered by the approved knowledge base.
- Consistent access to project information and sales assistance across agreed channels.
- Lead capture through WhatsApp and website conversations.
- Channel-specific guardrails and fallback handling.
- Human handoff and escalation workflows.
- Integration support for approved digital property experiences and available property media.

**Content angles:** Website-to-WhatsApp engagement; always-accessible sales assistance; one consistent sales conversation across channels; turning website visitors into identifiable enquiries.

**Boundary:** Proactive WhatsApp messaging and automated follow-ups depend on contact availability, customer consent, opt-in, templates, messaging windows and applicable platform policies.

### 4.5 Project-Wise Content & Microsite Integration

**Purpose:** Support targeted property discovery through project-specific information and digital experiences.

**Capabilities:**
- Project-specific content and configurations.
- Project-specific conversational experiences.
- Integration with individual project microsites where supported.
- Project information and pricing management.
- Categorised media storage for project-related content.
- Integration support for approved property experiences and available media.

**Content angles:** Every project has its own information context; project-specific discovery; connecting campaign or microsite interest to a relevant conversation.

**Boundary:** Third-party microsite integration depends on technical access, permissions and available integration capabilities. Custom microsite development is not implied.

### 4.6 Two-Way CRM Integration

**Purpose:** Synchronise prospect and sales information between the AI Sales Agent and an agreed CRM platform.

**Capabilities:**
- Integration with an agreed CRM organisation.
- Two-way synchronisation for agreed lead and opportunity information.
- Lead and opportunity creation or updates using upsert functionality and unique record identifiers.
- Updates to CRM records based on AI Sales Agent interactions.
- Synchronisation of agreed customer, lead and opportunity information.
- Agreed field mapping and opportunity-stage mapping.
- Maintenance of relevant prospect and conversation information.
- Phone-number-based duplicate identification, subject to agreed matching rules.
- Consolidated reporting for agreed CRM information.
- Integration retry and reconciliation processes.
- Testing of agreed CRM integration workflows.
- Lead qualification, activity tracking and sales-team assignment where separately configured.

**Content angles:** Conversations connected to CRM; fewer disconnected lead records; sales context carried into the pipeline; AI engagement linked to the sales team's system of record.

**Boundary:** CRM functionality, fields, mappings, source-of-truth rules, synchronisation direction and API limits must be agreed. Salesforce is an example of a supported CRM integration in the reference solution, not a mandatory product dependency.

### 4.7 Third-Party Portal & Channel Integration

**Purpose:** Connect supported lead-acquisition and property-discovery channels to the sales engagement workflow.

**Potential channels named in the reference scope:**
- Instagram and Meta channels.
- Property portals such as Magicbricks, Housing.com, 99acres and NoBroker.
- Website enquiries.
- Other agreed third-party acquisition channels.

**Capabilities:**
- Integration with supported channels and portals.
- Capture of available lead information.
- Capture of available prospect engagement signals.
- Connection of lead-acquisition and property-discovery sources to the central engagement workflow.

**Content angles:** Connecting fragmented lead sources; bringing portal and campaign enquiries into a coordinated workflow; reducing manual lead consolidation.

**Boundary:** Each integration depends on the platform's APIs, access permissions, available lead fields, event data and policies. Do not claim universal or plug-and-play connectivity with every portal.

### 4.8 Prospect Behaviour & Engagement Tracking

**Purpose:** Use available engagement signals to understand prospect activity and support relevant follow-up workflows.

**Potential signals include:**
- Advertisement interactions.
- Reel or campaign clicks.
- Property listing enquiries.
- Website and microsite enquiries.
- Other eligible digital touchpoints.
- Available engagement information held in an integrated CRM.

**Capabilities:**
- Capture and interpretation of available prospect engagement signals.
- Tracking of customer engagement and property-discovery interactions.
- Use of eligible signals to determine relevant follow-up actions.
- Use of integrated CRM information as a source of engagement signals where configured.

**Content angles:** Understanding what a prospect engaged with; connecting campaign interest to sales conversations; responding to intent signals rather than treating every lead identically.

**Boundary:** Tracking is limited to information exposed by the relevant platform or CRM and permitted by its access rules and customer permissions.

### 4.9 Automated WhatsApp Lead Engagement

**Purpose:** Support timely and personalised follow-ups based on eligible prospect interactions.

**Capabilities:**
- Personalised WhatsApp follow-up workflows.
- Follow-up triggers based on available engagement signals from integrated channels.
- Use of available CRM engagement information to initiate relevant follow-ups.
- Contextual follow-up based on the prospect's identified interest.
- Workflow targeting shortly after an eligible interaction where the required data and permissions are available.

**Content angles:** Timely follow-up; responding while interest is active; relevant messages based on prospect activity; reducing manual follow-up delays.

**Boundary:** Do not promise that every click or anonymous interaction can trigger a WhatsApp message. Contact details, permissions, customer consent, opt-in, approved templates and platform messaging rules must permit the communication. Avoid presenting a specific response-time guarantee unless it is part of a verified implementation commitment.

### 4.10 Centralised Lead Identification & Deduplication

**Purpose:** Coordinate prospect engagement across integrated acquisition channels and reduce duplicate enquiries.

**Capabilities:**
- Identify and match prospects across integrated channels using available identifiers.
- Use identifiers such as mobile numbers and product or project interest, subject to agreed matching rules.
- Consolidate duplicate enquiries for the same product or project.
- Maintain a unified prospect record where sufficient matching information exists.
- Reduce repetitive or unnecessary follow-up communication.
- Identify phone-number-based duplicates within the agreed CRM integration scope.

**Content angles:** One prospect, a more coordinated view; reducing duplicate follow-ups; bringing fragmented enquiries together; better continuity across channels.

**Boundary:** Matching quality depends on available identifiers and agreed rules. Do not claim perfect identity resolution or deduplication where information is incomplete.

### 4.11 AI-Powered Property Discovery & Recommendations

**Purpose:** Help prospects identify relevant properties based on their stated requirements.

**Capabilities:**
- Recommend suitable projects and properties.
- Match property options to budget.
- Consider preferred location.
- Consider property type and configuration.
- Consider other relevant preferences captured during the conversation.
- Use approved project, property and pricing information to support recommendations.

**Content angles:** Property discovery through conversation; recommendations shaped by buyer requirements; narrowing options by budget, location and configuration; guided discovery rather than static browsing.

**Boundary:** Recommendations are limited to the information, inventory attributes and criteria made available and approved for the solution. Do not imply live inventory or availability unless a connected source provides it.

### 4.12 Guided Conversational Sales Workflow

**Purpose:** Guide prospects through a structured sales journey from initial enquiry to relevant sales actions.

**Capabilities:**
- Structured conversations to understand prospect requirements.
- Sharing of relevant project information.
- Capture of contact details.
- Lead qualification.
- Guidance towards suitable properties and relevant sales actions.
- Suggestions for next steps based on requirements, preferences and conversation context.
- Execution of predefined sales actions across integrated systems.
- Preparation of relevant conversation context for the human sales team.

**Content angles:** A guided buying conversation; from curiosity to qualified enquiry; structured discovery; the next best sales step based on prospect context.

### 4.13 Private 3D Property Experiences

**Purpose:** Let prospects access supported private property experiences through the conversational interface.

**Capabilities:**
- Integration with supported private property experiences.
- Access to supported 3D virtual tours.
- Access to relevant property information through the conversation.
- Integration with approved property experiences and available media.

**Content angles:** Moving from chat to immersive property exploration; sharing a property experience in context; a richer digital discovery journey.

**Boundary:** The product integrates supported experiences and supplied media. It does not inherently create 3D tours or generate property media.

### 4.14 360-Degree & Animated Property Viewing

**Purpose:** Support immersive exploration of property layouts, interiors, views and surroundings.

**Capabilities:**
- Integration of supported 360-degree property viewing.
- Integration of supported animated visual experiences.
- Access to visual property experiences from the sales conversation where configured.

**Content angles:** Explore spaces remotely; richer property presentation; visual context within the digital sales journey.

**Boundary:** Custom production of 360-degree experiences, animations or property media is not implied.

### 4.15 Location Highlights & Connectivity

**Purpose:** Present relevant location context to support property discovery and evaluation.

**Capabilities:**
- Presentation of project surroundings.
- Nearby landmarks.
- Connectivity information.
- Nearby amenities.
- Other relevant location information supplied or approved for use.

**Content angles:** Beyond the floor plan; helping prospects understand the neighbourhood; location context as part of property discovery.

**Boundary:** Location details must be provided, available from an approved source or otherwise verified. Do not invent distances, travel times, landmarks or connectivity claims.

### 4.16 Automated Property Information Sharing

**Purpose:** Share relevant approved property information and sales collateral based on prospect requirements.

**Capabilities:**
- Automated sharing of project brochures.
- Sharing of images and videos.
- Sharing of property specifications.
- Sharing of approved pricing information and offers.
- Sharing of other approved sales collateral relevant to the conversation.

**Content angles:** The right brochure or property detail in the right conversation; less manual searching and forwarding; contextual content sharing.

**Boundary:** Only content provided, configured and approved for use can be shared.

### 4.17 Lead Qualification & Context Management

**Purpose:** Give the sales team meaningful enquiry context to support qualification and follow-up.

**Capabilities:**
- Capture prospect details.
- Capture preferences and budget.
- Capture project or property interest.
- Maintain relevant conversation history.
- Provide enquiry context for sales engagement.
- Track agreed lead qualification information and relevant prospect activity.

**Content angles:** More context than a name and phone number; understanding buyer requirements before the first sales call; better-informed sales conversations.

**Boundary:** Qualification depth depends on what the prospect shares and the qualification criteria configured for the business.

### 4.18 Human Handoff & Sales Team Escalation

**Purpose:** Transfer conversations to a human representative when requested or when human intervention is required.

**Capabilities:**
- Prospect-requested transfer to a human representative.
- AI-triggered escalation when intervention is required.
- Retention of relevant conversation context during handoff.
- User access configuration for human handoff.
- Central queue for pending conversations.
- Access to previous customer interactions through conversation history.
- Role-aware conversation visibility.
- Agent text and image replies through a central interface.
- Conversation resolution management.
- Handling of AI-escalated enquiries.
- Customer contact import and duplicate contact handling.

**Content angles:** AI and people working together; no need to restart the conversation; sales teams take over with context; human judgement at the right moment.

### 4.19 After-Hours Engagement & Callback Scheduling

**Purpose:** Capture enquiries outside working hours and facilitate follow-up by the sales team.

**Capabilities:**
- Capture enquiries outside business hours.
- Ask for the prospect's preferred callback time.
- Schedule a callback request for the following day where configured.
- Route callback requests to the relevant sales team.

**Content angles:** Enquiries do not have to wait for office hours; capture interest after hours; a clear next step when the team is unavailable.

**Boundary:** This is enquiry capture and callback coordination, not a promise that a human representative is available 24/7.

### 4.20 Site Visit Scheduling & Coordination

**Purpose:** Capture site-visit interest and coordinate scheduling with the sales team.

**Capabilities:**
- Capture site-visit requests.
- Capture preferred dates and times.
- Collect relevant details for coordination.
- Share or route scheduling information to the sales team.

**Content angles:** Turning online interest into an offline visit; making the next step clear; capturing preferred visit times within the conversation.

**Boundary:** Do not imply automatic calendar booking, confirmed appointment availability or booking-system integration unless those capabilities are specifically connected and configured.

### 4.21 AI Sales Agent Engagement Analytics & Visibility

**Purpose:** Provide visibility into prospect engagement and sales-related interactions across the AI Sales Agent.

**Capabilities:**
- Lead-source visibility.
- Prospect interaction reporting.
- Project-interest reporting.
- Duplicate lead identification visibility.
- WhatsApp engagement reporting.
- Lead qualification visibility.
- Human handoff reporting.
- Site-visit request reporting.
- Initial reporting on agreed customer-engagement and sales-visibility metrics.

**Content angles:** Visibility across the engagement journey; understanding where leads come from and what they do; connecting conversations to sales activity.

### 4.22 Security, Privacy & Access Governance

**Purpose:** Protect customer, prospect and business information by controlling who can access, view, retrieve, modify, export and act on data across the Propel platform and its connected AI workflows. Security and access governance are foundational product design considerations, not merely an optional chatbot feature. The specific controls enabled in a deployment depend on the implemented architecture, customer policies and agreed scope.

**Capabilities:**
- Role-based access control (RBAC) for platform users, administrators, sales teams, analysts and other authorised user groups.
- Configurable permissions governing access to customer records, lead details, conversation histories, project information, knowledge content, reports, administrative settings and system functions.
- Least-privilege access so users receive only the permissions needed for their assigned responsibilities.
- Role- and ownership-aware access to leads and customer records, including team, project or business-unit boundaries where configured.
- Controlled data export, download, bulk extraction and report access, with permissions restricted to authorised roles.
- Data masking or field-level restriction for sensitive customer information where supported and configured.
- AI access governance to restrict which knowledge sources, customer records and actions an AI agent can retrieve or use in a given context.
- Separation of prospect-facing information from private customer-specific information; verification and authorisation requirements before disclosing protected records or documents.
- Controls intended to prevent one customer’s private information from being exposed to another customer through conversation context, retrieval or connected workflows.
- Secure authentication and session-management controls, subject to the selected identity and application architecture.
- Protection of data in transit and at rest using security mechanisms supported by the deployed infrastructure.
- Secure API and integration practices, including controlled credentials, scoped access and protection of connected-system data.
- Administrative and user activity audit trails for relevant access, changes, exports and privileged actions where audit events are implemented.
- Data retention, archival and deletion rules aligned with the customer’s policies and applicable requirements, where configured.
- Tenant, project or organisational data segregation where required by the deployment architecture.
- Administrative governance for user provisioning, role assignment, permission review and access revocation.

**Illustrative role groups:** Super Administrator, Business Administrator, Sales Manager, Sales Representative, Marketing Manager, Analyst and Customer. These are examples only; role names, hierarchy and permissions should be configurable to the customer’s operating model.

**Two layers of access governance:**
- **Human access governance:** Controls what each authorised person can see, change, download or export.
- **AI access governance:** Controls what the AI agent can retrieve, disclose or do, based on the user, customer context, verification state, data classification and configured business rules.

**Content angles:** Who can see customer information; why a chatbot should not expose every record; role-based access explained; controlling database exports; protecting customer conversations; secure AI retrieval; privacy across multiple customers; security beyond the chat window.

**Boundary:** Do not claim certifications, regulatory compliance, specific encryption standards, penetration-test results, zero-risk security or that every listed control is already implemented. Validate the actual architecture, hosting configuration, identity controls, audit coverage, data flows and customer requirements before making implementation-specific claims.

### 4.23 Optional: Verified Customer Self-Service & Management Requests

**Purpose:** Allow existing customers to access eligible customer-specific services through a verified conversational experience.

**Capabilities:**
- Customer verification through OTP-based authentication.
- Alternative in-app tap-to-verify mechanism where supported by the existing application and authentication infrastructure.
- Retrieval and download of eligible customer documents, subject to availability and permissions.
- Guided workflows for complaints, service requests and general queries.
- Request tracking and status updates.
- Display of available reference numbers, progress updates and resolution information.
- Management escalation and routing based on request category and predefined rules.
- Request history and associated customer context for follow-up.

**Content angles:** Beyond prospect acquisition; verified self-service; customer requests through conversation; connecting customer support workflows.

**Boundary:** Depends on supported authentication, available customer records, document access and integration permissions. This is an optional capability, not automatically included in every deployment.

### 4.24 Optional: AI Conversation Intelligence & Continuous Learning

**Purpose:** Provide deeper visibility into chatbot performance, customer intent, response quality and opportunities to improve conversational outcomes.

**Capabilities:**
- Chatbot performance analytics across WhatsApp and website.
- Conversation volumes and unique users.
- Active sessions and response times.
- Engagement levels, completion rates and drop-off rates.
- Lead and sales-funnel analytics.
- Lead sources and project interests.
- Lead qualification and duplicate identification trends.
- WhatsApp engagement, human handoffs, callback requests and site-visit conversions.
- Customer intent and query trend analysis.
- Query hits and misses, including unanswered, partially answered, abandoned and unsuccessfully resolved queries.
- AI response quality evaluation against defined quality criteria.
- Conversation journey and drop-off analysis.
- Knowledge-gap and content-improvement insights.
- AI performance improvement recommendations based on observed performance.
- Sales opportunity and customer behaviour insights.
- Human handoff and escalation analytics.
- Continuous improvement tracking.
- Analytics export and reporting for authorised users.

**Content angles:** Learning from real conversations; finding questions the AI could not answer; uncovering customer intent; improving content based on query gaps; turning conversation data into sales and service insights.

**Important distinction:** Basic engagement visibility and deeper conversation intelligence are different layers. LLM and RAG enable responses using the knowledge base; they do not automatically provide the full analytics, quality evaluation, hit/miss analysis or improvement reporting described in this optional capability.

---

## 5. Prospect Journey: From First Touch to Sales Handoff

A typical configured journey can follow this sequence:

1. **Discover** — A prospect interacts with a website, advertisement, social channel, property portal or project microsite.
2. **Connect** — The prospect starts a conversation through WhatsApp Business or the website.
3. **Understand** — The AI Sales Agent interprets the enquiry and asks relevant questions to understand the prospect's requirements.
4. **Retrieve** — LLM and RAG capabilities retrieve relevant approved project, property and business information.
5. **Recommend** — The agent suggests relevant properties or projects based on available criteria such as budget, location, type and configuration.
6. **Inform** — The agent shares approved brochures, images, videos, specifications, pricing information, offers or supported property experiences.
7. **Qualify** — Contact details, preferences, budget, interests and conversation context are captured as configured.
8. **Coordinate** — Eligible workflows can initiate follow-ups, callback requests or site-visit coordination.
9. **Synchronise** — Agreed lead and opportunity information is created or updated in the connected CRM.
10. **Handoff** — A human representative takes over when requested or when escalation is required, with relevant context retained.
11. **Measure** — Engagement and sales-related interactions are reported through the configured analytics capabilities.
12. **Improve** — Where the optional conversation intelligence capability is enabled, query gaps, response quality and customer intent trends can inform improvement.

This is a configurable journey, not a guarantee that every step is available in every implementation.

---

## 6. Primary Users & Stakeholders

- **Prospective property buyers:** Ask questions, explore projects, compare relevant options and request next steps.
- **Sales representatives:** Receive qualified enquiries, conversation history and prospect context; respond to escalated conversations.
- **Sales managers:** Review lead engagement, sales handoffs, project interests and agreed performance indicators.
- **Marketing teams:** Understand available campaign and channel engagement signals and how they connect to enquiries.
- **CRM and operations teams:** Maintain lead records, mappings, workflows and integration processes.
- **Content and project administrators:** Maintain approved project information, pricing, brochures, media and knowledge sources.
- **Existing customers (optional module):** Access verified self-service and management-request workflows.

---

## 7. Business Outcomes the Product Is Designed to Support

Use these as intended outcomes, not guaranteed quantified results:

- Faster access to approved property and project information.
- More consistent responses across supported digital channels.
- Better capture of prospect requirements and buying context.
- More structured lead qualification.
- Reduced manual effort for repetitive information sharing and predefined sales workflows.
- Better coordination of leads from integrated acquisition channels.
- Reduced duplicate or repetitive follow-ups where matching data is available.
- More timely engagement when eligible interaction signals and permissions are available.
- Better continuity between AI conversations and human sales representatives.
- Improved visibility into lead sources, prospect interests and sales interactions.
- A more guided digital property-discovery experience.
- Better control over who can access customer information and which actions they can perform, where access controls are implemented.
- Reduced risk of inappropriate customer-data disclosure through configured human and AI access-governance controls.
- Opportunities to improve the knowledge base and conversational experience using observed query patterns.

Do not invent percentages, revenue uplift, conversion improvements, response-time guarantees, cost savings or other numerical ROI claims unless independently supplied and approved.

---

## 8. Differentiators & Messaging Themes

### Product differentiators

1. **Beyond a basic chatbot:** Combines conversational AI with predefined actions and sales workflows.
2. **Knowledge-grounded conversations:** Uses approved business content through RAG rather than relying only on general model knowledge.
3. **Sales journey orientation:** Supports discovery, qualification, recommendations, information sharing and next-step coordination.
4. **CRM-connected engagement:** Can synchronise agreed lead and opportunity data with a connected CRM.
5. **Multi-source lead context:** Can use available information from supported portals, campaigns, websites and CRM integrations.
6. **Prospect-aware follow-up:** Supports eligible follow-up workflows based on available engagement signals and permissions.
7. **Lead coordination:** Provides matching and duplicate identification using available identifiers and agreed rules.
8. **Human-in-the-loop:** Retains human handoff and escalation for situations that require a sales representative.
9. **Immersive discovery integrations:** Can connect conversations to supported 3D, 360-degree, animated and project-specific experiences.
10. **Performance visibility:** Offers engagement analytics, with deeper conversation intelligence available as an optional capability.
11. **Security and access governance:** Designed to support role-based human access, controlled data exports and AI retrieval restrictions, subject to implementation.

### Core messaging themes for reels

- From chatbot to AI sales agent.
- From scattered enquiries to coordinated lead engagement.
- From repetitive answers to contextual conversations.
- From a prospect question to a guided property-discovery journey.
- From anonymous interest signals to eligible, contextual follow-up.
- From disconnected conversations to CRM-connected sales context.
- From AI-only interaction to seamless AI-and-human collaboration.
- From basic chatbot metrics to deeper conversation intelligence.
- From static property information to connected immersive experiences.
- From after-hours enquiry loss to structured callback capture.
- From broad, uncontrolled data access to role-based permissions and governed AI access.
- From a generic chatbot security model to protection across users, customer records, integrations and AI retrieval.

---

## 9. Reel Content Pillars

The AI Reels Kit agent should use these pillars to generate varied content without repeating the same product pitch.

### Pillar A — Problem / Pain-Point Reels
Explore fragmented leads, slow responses, repetitive sales questions, disconnected channels, duplicate enquiries, after-hours enquiries and missing prospect context.

### Pillar B — Feature Demonstration Reels
Show one capability at a time: knowledge retrieval, property recommendations, lead qualification, brochure sharing, CRM synchronisation, human handoff, callback capture or site-visit coordination.

### Pillar C — Before vs After Reels
Contrast manual and fragmented workflows with a coordinated AI-assisted sales journey. Avoid unsupported claims that the product eliminates all manual work.

### Pillar D — Buyer Experience Reels
Tell the story from a prospect's point of view: asking questions, sharing requirements, exploring options, receiving relevant information and requesting a visit.

### Pillar E — Sales Team Productivity Reels
Show how sales representatives receive lead context, conversation history, qualification information and escalated conversations.

### Pillar F — Integration & Connected Ecosystem Reels
Explain how the product can connect WhatsApp, websites, CRM systems, supported property portals, campaign sources and project microsites.

### Pillar G — AI Explained Simply
Explain LLM, RAG, agentic AI, knowledge bases, intent recognition and guardrails in accessible language. Do not overstate what each technology does independently.

### Pillar H — Immersive Property Discovery Reels
Feature supported 3D tours, 360-degree viewing, animated property experiences, project microsites and location highlights.

### Pillar I — Analytics & Intelligence Reels
Cover lead-source visibility, customer intent, query hits and misses, drop-offs, response quality, knowledge gaps and continuous improvement. Distinguish standard engagement analytics from the optional deeper conversation-intelligence module.

### Pillar J — Industry Insight / Thought Leadership
Discuss the evolution of digital property sales, buyer expectations, speed-to-lead, conversational commerce, AI-assisted sales and human-plus-AI selling. Keep general industry commentary distinct from confirmed product functionality.

### Pillar K — Use-Case / Scenario Reels
Build short scenarios around a buyer looking for a home within a budget, a prospect asking about amenities, a late-night enquiry, a duplicate portal lead, a buyer requesting a brochure or a prospect asking for a site visit.

### Pillar L — Optional Capability Spotlights
Create clearly labelled content for verified customer self-service and AI conversation intelligence. Do not present optional modules as automatically included in the core product.

### Pillar M — Trust, Security & Responsible AI
Create security-focused reels about role-based access control, least-privilege permissions, customer-data visibility, controlled exports, secure integrations, audit trails, data separation and AI access governance. Explain the difference between controlling what employees can access and controlling what the AI agent can retrieve or disclose. Use practical business scenarios and simple visual metaphors. Do not imply certifications, guaranteed security, regulatory compliance or implemented technical controls unless independently verified for the specific deployment.

---

## 10. Recommended Reel Storytelling Frameworks

The content-generation agent may use these formats:

- **Hook → Problem → Product capability → Outcome → CTA**
- **POV scenario → AI interaction → Sales-team benefit → CTA**
- **Before → After → How it works → CTA**
- **Myth → Reality → Product explanation → CTA**
- **One feature, one use case → Demonstration → Benefit → CTA**
- **Question → Short explanation → Practical example → CTA**
- **Fragmented workflow → Connected workflow → Product reveal**
- **Buyer journey in 5 steps → Product role at each step**
- **AI vs manual process → Balanced comparison → Human handoff**
- **Problem-led mini-story → Resolution → Product reveal**

### Suggested CTA styles

- “See how an AI sales agent can support your property sales journey.”
- “Explore a smarter way to engage property enquiries.”
- “Discover how AI can connect conversations with your sales workflow.”
- “Talk to Starlight about an AI-powered sales experience.”
- “See how your sales journey could work with Propel.”

CTAs should be adapted to the platform, audience and campaign objective. Do not invent a live demo URL, phone number, email address or DM keyword.

---

## 11. Accuracy, Claims & Content Guardrails

The AI Reels Kit agent must follow these rules whenever generating content from this file.

### Always preserve these distinctions

- Propel is an **AI Sales Agent**, not merely a generic chatbot.
- LLM generates language; RAG retrieves relevant information from approved knowledge sources; agentic workflows execute predefined actions within configured boundaries.
- LLM and RAG do not automatically provide CRM integration, portal integration, proactive WhatsApp messaging, analytics or automated business actions.
- CRM, portal, microsite and other external integrations depend on API availability, permissions, data access and configuration.
- WhatsApp follow-ups depend on contact details, consent, opt-in, approved templates, messaging windows and platform policies.
- Lead matching and deduplication depend on available identifiers and agreed matching rules.
- Property recommendations depend on approved property information and configured criteria.
- Pricing and availability must come from an approved, current connected source. Never fabricate prices, discounts, unit availability or inventory status.
- 3D, 360-degree and animated experiences are integrations with supported experiences or supplied media; do not claim the product automatically creates those assets.
- Site-visit coordination captures preferences and routes requests; do not claim confirmed booking or calendar integration unless configured.
- After-hours engagement captures enquiries and callback preferences; do not claim that human sales representatives are available 24/7.
- Analytics coverage depends on available and accessible data.
- Verified customer self-service and AI conversation intelligence are optional modules.
- Security, privacy and access governance are foundational product design considerations. The actual controls available in a deployment depend on the implemented architecture and agreed scope.
- RBAC governs human access; AI access governance separately governs what the AI can retrieve, disclose or do. Do not assume that configuring user roles alone automatically secures every AI retrieval path.
- Customer-specific information, records and documents must only be disclosed through appropriately authorised and, where required, verified workflows.
- Data export, bulk download, masking, audit trails, encryption, retention and tenant segregation must be described as implementation-dependent unless confirmed.
- Never claim a security certification, regulatory compliance status, specific encryption standard, penetration-test result or absolute protection unless supported by current evidence.

### Never invent

- Client names, customer names, project names or endorsements.
- Client credentials, API keys, passwords, tokens, invitation links or private URLs.
- Live inventory, unit availability, prices, discounts, offers or property specifications.
- Integration partnerships or certifications not explicitly confirmed.
- Guaranteed conversion rates, revenue growth, response times, savings or ROI percentages.
- Claims of perfect accuracy, zero hallucinations, zero missed leads or complete automation.
- Specific customer results, testimonials or case studies.
- Product features not described in this knowledge base.

### Safe wording

Prefer:
- “designed to support”
- “can help”
- “where configured”
- “based on available and approved information”
- “subject to integration availability and permissions”
- “supports”
- “can be integrated with”
- “within agreed business rules”

Avoid absolute claims such as:
- “guarantees every lead is captured”
- “never misses a customer”
- “100% accurate AI”
- “integrates with every portal”
- “automatically messages everyone who clicks an ad”
- “real-time live inventory” unless a verified live inventory connection is in scope.

---

## 12. Visual Direction for AI Reels Kit

Use the following as creative guidance, not as mandatory product UI specifications:

- **Overall feel:** Premium B2B SaaS, modern AI technology, confident and clean.
- **Industry context:** Real estate sales, property discovery, sales teams, digital customer journeys and CRM workflows.
- **Visual metaphors:** Scattered lead sources becoming one pipeline; a conversation transforming into a qualified lead; a knowledge library powering an AI response; a prospect journey moving through connected stages; AI handing context to a human representative; role-based access gates; protected customer records; permission layers; secure data flows; an AI retrieval boundary.
- **Security scenes:** Illustrative role-permission matrices, masked customer fields, approval steps for exports, access logs and a visual distinction between employee permissions and AI retrieval permissions. Keep screens generic and illustrative unless authentic product UI is supplied.
- **UI scenes:** WhatsApp-style conversations, website chat widgets, project cards, property information panels, CRM lead records, sales pipeline views, analytics dashboards and supported immersive property experiences.
- **Motion ideas:** UI morphs, data-flow transitions, message-to-lead transformations, connected-channel animations, workflow progressions and clean dashboard reveals.
- **Tone:** Intelligent, practical, trustworthy, sales-oriented and easy to understand.
- **Avoid:** Science-fiction robots, exaggerated holograms, generic AI brain imagery, unreadable dashboard clutter, fake platform logos, fabricated product screenshots and unsupported numeric counters.

Do not reproduce another product's exact interface or brand identity. Any generated UI should be illustrative unless authentic Propel product screenshots are supplied.

---

## 13. Audience & Tone Guidance

### Primary audience
- Real estate developers and builders.
- Heads of Sales and Sales Directors.
- Marketing leaders responsible for lead generation.
- CRM, digital transformation and technology leaders.
- IT, information security, data protection and risk stakeholders evaluating AI-enabled customer-data workflows.
- Property sales operations teams.

### Secondary audience
- Channel sales and partner-management teams.
- Customer experience and customer service leaders.
- Business owners evaluating AI-enabled sales operations.

### Recommended tone
- Business-first and outcome-oriented.
- Clear, direct and credible.
- Explain technical concepts in plain language.
- Avoid excessive AI hype and jargon.
- Make one key point per short-form reel.
- Use realistic property-sales scenarios.
- Present AI as a capability that supports the sales team, not as a blanket replacement for people.

---

## 14. Product Scope Summary

| Capability area | Core product capability | Configuration / dependency note |
|---|---|---|
| Content management | Approved content repository, media library, knowledge updates and administration | Requires approved content and authorised users |
| Security & access governance | Role-based permissions, least-privilege access, controlled exports, AI retrieval restrictions and auditability | Foundational design pillar; specific controls depend on architecture, configuration and agreed scope |
| Conversational AI | LLM and RAG-based responses | Depends on configured models and knowledge sources |
| Agentic AI | Intent interpretation and predefined sales actions | Limited to agreed workflows and permissions |
| Channels | WhatsApp Business and website | Channel setup, platform policies and access required |
| Project content | Project-wise content and microsite integration | Microsite access and supported integration required |
| CRM | Two-way lead and opportunity synchronisation | CRM API, field mapping and rules required |
| Portals and channels | Supported lead-source and engagement integrations | Depends on platform API and permissions |
| Engagement tracking | Available prospect interaction signals | Depends on accessible event and contact data |
| WhatsApp follow-up | Personalised eligible follow-up workflows | Consent and messaging-policy compliance required |
| Lead deduplication | Matching and consolidation using available identifiers | Depends on matching rules and data quality |
| Property recommendations | Matching by budget, location, type, configuration and preferences | Depends on approved property data |
| Guided sales | Structured discovery, qualification and next-step workflows | Depends on configured business process |
| 3D / 360 experiences | Integration with supported property experiences | Media and experience must be available |
| Location information | Nearby landmarks, connectivity and amenities | Requires approved and reliable information |
| Collateral sharing | Brochures, images, videos, specifications, pricing and offers | Requires approved collateral |
| Lead context | Prospect details, preferences, interests and conversation history | Depends on information captured |
| Human handoff | Central queue, role-aware access and conversation context | Requires configured users and routing |
| Callback scheduling | After-hours enquiry and callback preference capture | Requires agreed routing workflow |
| Site visits | Visit-interest and preferred date/time capture | Coordination workflow; booking integration not implied |
| Engagement analytics | Lead sources, interactions, interests, qualification, handoffs and visit requests | Coverage depends on available data |
| Verified self-service | OTP / supported in-app verification, documents and requests | Optional module; depends on existing systems |
| Conversation intelligence | Query analysis, quality evaluation, intent trends and improvement insights | Optional module; depends on captured conversation data |

---

## 15. Naming & Brand Usage Rules

- Always use the product name **Propel AI Sales Agent** on first mention.
- Use **Propel** in subsequent references where the context is clear.
- Do not append trademark symbols unless the brand is formally registered and approved for use.
- Attribute the product to **Starlight Tech Services**.
- Do not use any end-customer, implementation partner or client-specific brand names from source proposals.
- Do not reuse private demo links, invitation URLs, access tokens or credentials from reference materials.

---

## 16. Instructions to the AI Reels Kit Agent

When this file is used as product context:

1. Treat this document as the primary product capability reference for Propel AI Sales Agent.
2. Select one product capability, problem, audience or use case as the focus of each reel.
3. Generate distinct angles across the content pillars; avoid repeating the same hook and feature combination.
4. Keep each reel focused on one core message unless the requested format is a product overview.
5. Translate technical capabilities into clear business value without changing their meaning.
6. Use realistic real-estate prospect and sales-team scenarios.
7. Clearly label optional modules when featuring verified customer self-service or AI conversation intelligence. Treat Security, Privacy & Access Governance as a foundational product pillar, while making clear that the exact controls available depend on implementation.
8. Preserve all dependencies and limitations in Section 11.
9. Do not introduce client names, project names, credentials, private links, commercial terms or client-specific details.
10. Do not invent product UI, performance metrics, customer results, integrations or guarantees.
11. If a reel requires a product screenshot, real project media, testimonial or verified metric that is not provided, use a clearly illustrative visual or flag the missing asset rather than fabricating it.
12. When asked for multiple reels, vary the content pillar, audience perspective, storytelling framework, hook and visual treatment.
13. Prefer a strong opening hook, short sentences, clear on-screen text and a single CTA.
14. Make the distinction between core capabilities and optional modules explicit whenever relevant.
15. If a requested claim cannot be supported by this file, state that it needs confirmation instead of presenting it as fact.
16. Include security-focused reels as a regular content-generation capability, not only when explicitly requested. Rotate them into content plans alongside product, workflow, integration and analytics topics.
17. For security reels, select one specific angle per reel—for example RBAC, least privilege, customer-data visibility, controlled exports, AI retrieval boundaries, customer-data separation, audit trails or secure integrations.
18. Explain human access governance and AI access governance as separate but complementary controls. Do not imply that ordinary user roles alone automatically restrict every AI response or retrieval operation.
19. Use credible, non-alarmist scenarios such as a sales representative seeing only assigned leads, an analyst accessing aggregated reports, an export requiring elevated permission, or an AI agent being prevented from retrieving another customer’s private record. Label these as illustrative scenarios unless confirmed in a deployed configuration.
20. Never use fear-based claims such as “hack-proof”, “100% secure”, “zero data leakage” or “fully compliant”. Do not invent certifications, encryption standards, security audits or technical implementation details.

---

## 17. Source & Interpretation Notes

This knowledge base is derived from:
- A Starlight modular AI Sales Assistant implementation proposal.
- A separate Starlight product Markdown file used as a reference for product knowledge organisation and short-form video content structure.

The separate reference product's unrelated operating-system capabilities—such as construction progress management, demand invoicing, buyer handover and channel-partner MIS—are **not** included as Propel capabilities.

Client, end-client and intermediary names; proposal references and dates; commercial figures; addresses; contact details; account identifiers; private demo and invitation URLs; and implementation-specific credentials have been excluded.

Where the source proposal describes an integration or capability as conditional, configurable, optional or dependent on available data, this document preserves that qualification. This file describes the product capability catalogue and is not a promise that every capability is included in every customer deployment.
