# FAMILY HOUSEHOLD MANAGEMENT PLATFORM

## Product Requirements Document (PRD)

**Document Version:** 1.0\
**Document Date:** 14 November 2026\
**Status:** Initial Product Specification\
**Product Category:** Family Management, Household Accounting,
Communication & Digital Life Archive\
**Primary Development Reference:** Claude Code / AI-assisted software
engineering\
**Knowledge Management Framework:** Tiago Forte -- Building a Second
Brain\
**Organizational Framework:** PARA + CODE + Progressive Summarization

------------------------------------------------------------------------

# 1. PRODUCT VISION

## 1.1 Product Overview

Family Household Management Platform (FHMP) adalah aplikasi terintegrasi
untuk mengelola seluruh aktivitas kehidupan rumah tangga dan keluarga,
mulai dari transaksi keuangan, pengelolaan aset, hubungan keluarga,
komunikasi, keamanan, perencanaan aktivitas, hingga dokumentasi
perjalanan hidup keluarga.

Aplikasi harus mampu merepresentasikan rumah tangga sebagai suatu
ekosistem yang memiliki: - Individu dan anggota keluarga. - Satu atau
lebih pasangan. - Anak dan keluarga besar. - Satu atau lebih rumah
tangga. - Aset dan kewajiban. - Arus kas dan aktivitas ekonomi. -
Aktivitas dan agenda keluarga. - Dokumentasi dan arsip kehidupan. - Hak
akses berdasarkan hubungan dan tingkat privasi.

Aplikasi tidak boleh dibatasi oleh asumsi bahwa satu keluarga hanya
terdiri dari satu pasangan dan anak-anak. Relasi harus fleksibel, tetapi
akses terhadap data keuangan, rahasia, lokasi, dan dokumen legal tetap
dikontrol secara terpisah.

## 1.2 Vision Statement

"One Platform to Manage, Preserve, and Connect Every Aspect of Family
Life."

Menjadi pusat pengelolaan kehidupan keluarga yang memungkinkan seluruh
anggota keluarga mencatat, mengelola, memahami, merencanakan, dan
mengarsipkan perjalanan hidup mereka dalam satu ekosistem digital yang
aman dan terintegrasi.

## 1.3 Product Objectives

1.  Menggantikan pencatatan keuangan rumah tangga yang tersebar di buku,
    Excel, dan aplikasi berbeda.
2.  Menyediakan gambaran kondisi finansial rumah tangga secara
    real-time.
3.  Mengetahui nilai aset, kewajiban, dan estimasi harga jual aset.
4.  Mengelola hubungan antarindividu dan antarrumah tangga.
5.  Menyediakan komunikasi keluarga yang terintegrasi.
6.  Menjaga dokumen penting dan catatan pribadi dengan mekanisme
    keamanan yang memadai.
7.  Membantu keluarga merencanakan kegiatan dan mengelola waktu.
8.  Menjadi arsip digital perjalanan hidup keluarga dalam jangka
    panjang.
9.  Memungkinkan data dan dokumentasi diwariskan atau diteruskan melalui
    mekanisme yang terkontrol.

## 1.4 Product Principles

-   **Family First:** seluruh fitur harus mempertimbangkan konteks
    hubungan keluarga.
-   **Financial Accuracy:** setiap transaksi keuangan harus dapat
    ditelusuri dan direkonsiliasi.
-   **Privacy by Design:** data pribadi tidak otomatis menjadi data
    bersama.
-   **Relationship Flexibility:** mendukung struktur keluarga yang
    kompleks.
-   **Data Ownership:** pengguna memiliki kendali atas data dan
    dokumentasinya.
-   **Long-term Preservation:** data harus dapat dipertahankan dan
    diekspor.
-   **Offline-aware:** pencatatan dasar tetap dapat dilakukan ketika
    koneksi terbatas.
-   **AI-ready:** arsitektur memungkinkan integrasi AI tanpa menjadikan
    AI sebagai sumber kebenaran data transaksi.

------------------------------------------------------------------------

# 2. USER PERSONAS & ROLES

## 2.1 Primary Personas

### A. Household Owner

Individu yang membuat atau mengelola rumah tangga.

Responsibilities: - Membuat household. - Mengundang anggota. - Mengelola
hak akses. - Melihat ringkasan finansial sesuai kewenangan. - Mengelola
pengaturan rumah tangga.

### B. Household Administrator

Individu yang diberi kewenangan mengelola administrasi rumah tangga.

Responsibilities: - Mengelola data anggota. - Mengelola kategori
transaksi. - Mengelola agenda. - Mengelola aset. - Mengelola konfigurasi
aplikasi.

### C. Household Member

Anggota keluarga yang tergabung dalam satu atau lebih rumah tangga.

Responsibilities: - Mencatat transaksi sesuai izin. - Melihat informasi
yang dibagikan. - Mengikuti agenda. - Berkomunikasi. - Mengelola
dokumentasi pribadi.

### D. Child / Dependent

Anggota keluarga dengan hak akses terbatas.

Responsibilities: - Mengakses agenda dan informasi yang diizinkan. -
Menggunakan fitur komunikasi sesuai kebijakan wali. - Melihat
dokumentasi yang dibagikan.

### E. External / Extended Family

Kerabat atau anggota keluarga dari rumah tangga lain.

Responsibilities: - Mengakses informasi yang secara eksplisit
dibagikan. - Berkomunikasi melalui channel yang diizinkan. - Mengikuti
agenda atau aktivitas tertentu.

## 2.2 Role-Based Access Control (RBAC)

Role tidak boleh menjadi satu-satunya mekanisme pengamanan.

Gunakan kombinasi: - User Role. - Household Membership. -
Relationship. - Resource Ownership. - Permission. - Data
Classification. - Sharing Policy.

Contoh: seorang individu dapat menjadi administrator pada Household A,
anggota pada Household B, orang tua pada Household C, dan pemilik
pribadi atas aset tertentu.

Hak akses harus dievaluasi berdasarkan konteks resource, bukan sekadar
role global.

------------------------------------------------------------------------

# 3. SYSTEM MODULES

Sistem dibagi menjadi 10 domain utama.

  ID       Module                                   Priority
  -------- ---------------------------------------- ----------
  MOD-01   Identity & Access Management             Critical
  MOD-02   Family & Household Relationship          Critical
  MOD-03   Household Accounting                     Critical
  MOD-04   Asset & Depreciation Management          High
  MOD-05   Communication & Secret Notes             High
  MOD-06   Will & Legacy Management                 High
  MOD-07   Location & Family Safety                 High
  MOD-08   Calendar, Agenda & Reminder              High
  MOD-09   Multimedia & Digital Archive             High
  MOD-10   Reporting, Import/Export & Integration   High

------------------------------------------------------------------------

# 4. FUNCTIONAL REQUIREMENTS

# MOD-01: IDENTITY & ACCESS MANAGEMENT

## 4.1 Authentication

System must support: - Email registration. - Email/password
authentication. - Email verification. - Password reset. - Optional phone
number verification. - OAuth authentication (Google as initial
candidate). - Multi-factor authentication. - Session management. -
Device management. - Account recovery.

## 4.2 User Profile

Each user must have: - Unique user ID. - Full name. - Display name. -
Profile picture. - Date of birth (optional). - Email. - Phone number
(optional). - Gender (optional). - Timezone. - Preferred language. -
Privacy settings. - Account status.

Sensitive profile fields must not automatically be visible to other
household members.

## 4.3 Access Control

Requirements: - Support multiple roles. - Support custom permissions. -
Support resource-level permissions. - Support temporary sharing. -
Support revoking access. - Maintain audit logs. - Separate personal data
from shared household data.

Acceptance Criteria: - One user can join multiple households. - One user
can hold different roles in different households. - Revoking membership
immediately removes access to protected household resources. - API
authorization must be enforced server-side, not only through frontend
visibility.

# MOD-02: FAMILY & HOUSEHOLD RELATIONSHIP MANAGEMENT

## 5.1 Core Concept

The application must distinguish three concepts:

1.  Person: an individual human identity.
2.  Relationship: a connection between two individuals.
3.  Household: a group or domestic unit with its own membership and
    resources.

These three concepts must never be represented as one database entity.

## 5.2 Relationship Types

The system must support configurable relationship types: - Husband. -
Wife. - Spouse. - Child. - Biological parent. - Adoptive parent. -
Step-parent. - Sibling. - Grandparent. - Grandchild. - Guardian. -
Dependent. - Relative. - Other custom relationships.

Relationship data must support: - Person A. - Person B. - Relationship
type. - Directionality. - Effective date. - End date (optional). -
Status. - Verification status. - Notes. - Supporting documents
(optional).

A relationship can be represented in both directions where appropriate.

Example: - A is parent of B. - B is child of A.

The system must maintain consistency between these reciprocal
representations.

## 5.3 Multiple Spouses and Children

The system must support: - One individual connected to multiple spouse
relationships. - Multiple children. - Children with different parents. -
Stepchildren. - Adopted children. - Guardianship. - Multiple households
involving the same individual. - Complex family trees.

The system must not enforce a universal one-to-one spouse constraint.

However, the system must distinguish: - Biological relationship. -
Social/family relationship. - Legal marital relationship. - Household
membership.

Legal marital relationships must support jurisdiction-specific
validation without assuming that every recorded relationship has legal
recognition.

## 5.4 Household Management

A household can have: - Multiple adult members. - Multiple children. -
Multiple administrators. - Multiple associated external family
members. - Separate financial accounts. - Separate assets. - Shared
assets. - Separate privacy policies.

Household attributes: - Household ID. - Household name. - Description. -
Primary address (optional). - Timezone. - Currency. - Owner. - Status. -
Creation date.

A person can belong to several households simultaneously.

## 5.5 Family Tree Visualization

Provide: - Hierarchical tree view. - Expand/collapse branches. -
Relationship details. - Person profile preview. - Household grouping. -
Search by person. - Filter by relationship. - Timeline of relationship
changes.

The tree view must not assume a strictly binary or single-parent family
model.

## 5.6 Family Invitations

Support: - Email invitations. - Invitation links. - Expiration dates. -
Invitation approval. - Relationship confirmation. - Membership
approval. - Invitation revocation.

For minors, account creation and access must be managed through an
authorized guardian workflow.

Acceptance Criteria: - A person can be connected to more than one
household. - A household can have multiple spouse relationships. -
Family tree visualization can represent multiple parents and multiple
relationship types. - Removing someone from a household does not
automatically erase their identity or historical relationships. - A
household membership change does not automatically transfer ownership of
personal assets.

# MOD-03: HOUSEHOLD ACCOUNTING

## 6.1 Core Accounting Concept

This module is the financial backbone of the application.

Use double-entry accounting internally, with a simplified user
experience for daily household recording.

The application must support both: - Simple cashbook mode. - Accounting
ledger mode.

Every confirmed financial transaction must have a traceable accounting
impact.

## 6.2 Account Structure

Use hierarchical Chart of Accounts (COA).

Default account categories:

### Assets

-   Cash.
-   Bank accounts.
-   E-wallet.
-   Inventory.
-   Vehicles.
-   Electronics.
-   Furniture.
-   Property.
-   Investments.
-   Other assets.

### Liabilities

-   Credit card payable.
-   Personal loans.
-   Mortgage.
-   Installment obligations.
-   Other liabilities.

### Equity

-   Opening balance.
-   Household equity.
-   Owner contribution.
-   Retained household surplus.

### Income

-   Salary.
-   Business income.
-   Freelance income.
-   Rental income.
-   Investment income.
-   Gifts.
-   Other income.

### Expenses

-   Food.
-   Transportation.
-   Utilities.
-   Education.
-   Healthcare.
-   Housing.
-   Entertainment.
-   Family activities.
-   Insurance.
-   Maintenance.
-   Other expenses.

COA must be hierarchical, customizable, importable/exportable,
household-specific, and versionable.

## 6.3 Transaction Management

Transaction types: - Income. - Expense. - Transfer. - Purchase. -
Sale. - Loan. - Debt repayment. - Receivable. - Payable. - Asset
acquisition. - Asset disposal. - Adjustment.

Transaction fields:

  Field            Description
  ---------------- --------------------------------
  Transaction ID   Unique identifier
  Date             Transaction date
  Description      Transaction details
  Type             Transaction classification
  Amount           Monetary value
  Currency         Currency
  From Account     Source account
  To Account       Destination account
  Category         COA category
  Household        Associated household
  Person           Associated person
  Counterparty     Seller, buyer or recipient
  Payment Method   Cash, bank, e-wallet, etc.
  Attachment       Receipt or supporting document
  Notes            Additional information
  Status           Draft, pending, posted, voided
  Created By       User who created it
  Approved By      Optional approver

Requirements: - Add transaction using a simple form. - Add transaction
through advanced accounting form. - Edit draft transactions. - Reverse
posted transactions using compensating entries. - Support recurring
transactions. - Support attachments. - Support transaction search. -
Support filtering by period, category, member, and account. - Support
transaction audit history.

Posted transactions must not be silently deleted or modified.

## 6.4 Transaction Form

Provide two interfaces:

**Simple Form** - Date. - Income/Expense/Transfer. - Amount. -
Category. - Account. - Description. - Attachment.

**Advanced Form** - Debit account. - Credit account. - Journal entry. -
Counterparty. - Cost center / household member. - Reference number. -
Supporting documents.

The system should allow the user to switch between these modes.

## 6.5 Tree View Accounting

Provide hierarchical navigation for: - Chart of Accounts. - Assets. -
Liabilities. - Income. - Expenses. - Household members' financial
allocations. - Asset categories.

Tree view must support: - Expand/collapse. - Drag-and-drop reordering
where safe. - Inline editing for configurable metadata. - Search. -
Totals at parent nodes. - Drill-down to underlying transactions.

The tree view must not permit unsafe manipulation of posted accounting
records.

## 6.6 Financial Dashboard

Display: - Total income. - Total expenses. - Net cash flow. - Total
assets. - Total liabilities. - Net worth. - Monthly savings. - Expense
distribution. - Income distribution. - Cash and bank balances. - Asset
value trends.

Provide daily, weekly, monthly, yearly, and custom date range views.

Formulas:

-   Net Worth = Total Assets - Total Liabilities
-   Net Cash Flow = Cash Inflows - Cash Outflows
-   Savings Rate = (Income - Expenses) / Income × 100%

For transactions involving asset purchases, the system must distinguish
cash movement from expense recognition to prevent double-counting.

## 6.7 Excel Integration

Import: - XLSX. - CSV.

Export: - XLSX. - CSV. - PDF reports.

Excel import features: - Column mapping. - Preview before import. - Data
validation. - Duplicate detection. - Error reporting. - Import
history. - Rollback of unposted import batches.

Excel export features: - Transaction ledger. - Journal entries. -
Balance sheet. - Income and expense report. - Asset register. -
Depreciation schedule. - Cash flow report. - Custom reports.

Exported data must preserve the hierarchy of accounts and include
transaction IDs for traceability.

## 6.8 Financial Reconciliation

Support: - Opening balances. - Bank reconciliation. - Cash
reconciliation. - Adjustment entries. - Period closing. - Period
locking.

Acceptance Criteria: - Every posted journal entry must satisfy total
debit = total credit. - Transfers between accounts must not be counted
as income or expense. - Asset purchases must not automatically be
classified as operating expenses. - Reports must be reproducible from
underlying journal entries. - Imported transactions must be traceable to
their original import batch.

# MOD-04: ASSET & DEPRECIATION MANAGEMENT

## 7.1 Asset Registry

Every household can maintain an asset register.

Asset examples: - House. - Land. - Motorcycle. - Car. - Laptop. -
Smartphone. - Television. - Furniture. - Appliances. - Tools. - Other
valuable possessions.

Asset fields: - Asset ID. - Asset name. - Asset category. -
Description. - Owner. - Household. - Purchase date. - Purchase price. -
Acquisition costs. - Initial value. - Current book value. - Estimated
market value. - Useful life. - Residual value. - Depreciation method. -
Depreciation start date. - Condition. - Warranty. - Location. - Serial
number. - Photo. - Purchase receipt. - Maintenance history. - Disposal
status.

## 7.2 Depreciation Engine

Support: - Straight-line depreciation. - Declining balance
depreciation. - Double-declining balance (optional). - Units of
production (future extension). - Manual depreciation adjustment.

Straight-line formula:

Annual Depreciation = (Acquisition Cost - Residual Value) / Useful Life

Monthly Depreciation = Annual Depreciation / 12

Book Value = Acquisition Cost - Accumulated Depreciation - Impairment

The system must enforce: - Book value cannot fall below residual value
under normal depreciation. - Depreciation cannot continue after
disposal. - Depreciation schedule must be auditable. - Changes in useful
life or residual value must be versioned and traceable.

## 7.3 Estimated Minimum Selling Price

This is one of the product's key differentiators.

The recommendation must distinguish three concepts:

**A. Accounting Book Value**\
The remaining carrying value based on depreciation.

**B. Estimated Market Value**\
An estimated current market price based on user-entered comparable
prices, historical sales, external market data (if available), asset
condition, age, brand/model, and completeness.

**C. Economic Break-even Price**\
The minimum selling price needed to recover the asset's remaining
economic cost, taking into account applicable selling costs and the
user's selected definition of "not losing money."

Recommended calculation:

Minimum Net Proceeds = Target Recovery Value

Minimum Gross Selling Price = (Target Recovery Value + Selling Costs) /
(1 - Selling Fee Percentage)

Pricing policies: 1. Recover remaining book value. 2. Recover original
acquisition cost. 3. Recover original acquisition cost adjusted for
ownership costs. 4. Use estimated market value. 5. Set a custom target.

The system must never automatically claim that book value equals market
value or that depreciation-adjusted price guarantees no economic loss.

Example:

A laptop was purchased for Rp15,000,000. - Acquisition cost:
Rp15,000,000. - Useful life: 5 years. - Residual value: Rp1,500,000. -
Ownership duration: 2 years. - Depreciation method: Straight-line.

Annual depreciation:

(Rp15,000,000 - Rp1,500,000) / 5 = Rp2,700,000.

Accumulated depreciation after 2 years:

Rp5,400,000.

Remaining book value:

Rp9,600,000.

If the user selects book value recovery as their target, the application
calculates a selling-price floor based on this value and selling costs.
It must also show estimated market value separately.

## 7.4 Asset Sale Assistant

When selecting "Sell Asset", display: - Purchase price. - Accumulated
depreciation. - Current book value. - Estimated market value. - Expected
selling fees. - Recommended minimum price. - Suggested listing price. -
Expected gain/loss. - Historical maintenance costs.

Allow: - Mark asset as for sale. - Record buyer. - Record sale price. -
Record selling fees. - Generate disposal journal entries. - Calculate
accounting gain/loss.

Acceptance Criteria: - The application generates a depreciation
schedule. - The user can compare book value with estimated market
value. - The system generates a minimum selling price according to the
selected policy. - Sale transactions update asset status and accounting
records. - Asset disposal stops future depreciation.

# MOD-05: FAMILY COMMUNICATION & PRIVATE NOTES

## 8.1 Chat

Support: - One-to-one chat. - Household group chat. - Family group
chat. - Custom group chat. - Text messages. - Image messages. - Video
messages. - Document sharing. - Voice messages. - Message replies. -
Message reactions. - Message editing with audit metadata. - Message
deletion according to retention policy. - Read receipts (optional). -
Push notifications. - Message search.

Each conversation must have explicit membership and permissions.

## 8.2 Secret Notes

Provide a dedicated private note module.

Use cases: - Personal diary. - Financial information. - Private
reminders. - Sensitive family notes. - Personal documentation. - Private
instructions.

Privacy levels: 1. Private: accessible only by the owner. 2. Selected
users: accessible to explicitly authorized individuals. 3. Household
restricted: accessible to designated household roles. 4. Shared: visible
to authorized household members.

Requirements: - Encryption at rest. - Transport encryption. - Access
control. - Access history. - Optional expiration date. - Secure
sharing. - Revocation of access. - Optional end-to-end encryption for
private notes.

The system must not expose private notes through normal household search
or dashboards.

## 8.3 Private Data Classification

Every resource must have a classification: - PUBLIC. - HOUSEHOLD. -
RESTRICTED. - PRIVATE. - HIGHLY_SENSITIVE.

Authorization must be checked on every API request.

# MOD-06: WILL & FAMILY LEGACY MANAGEMENT

## 9.1 Purpose

Provide a secure digital repository for important family legacy
information.

The module is intended for documentation, organization, and controlled
access. It must not claim to automatically create a legally valid will.

## 9.2 Will Management

Features: - Create will record. - Upload will document. - Attach
supporting documents. - Identify intended beneficiaries. - Record asset
references. - Record instructions. - Record document date. - Record
version. - Record witnesses or legal professionals (optional). - Record
signing status. - Record review date. - Store legal consultation notes.

Document states: - Draft. - Reviewed. - Signed. - Revoked. -
Superseded. - Archived.

A digital record or upload is not automatically equivalent to a legally
valid testamentary document. Legal validity, witnessing, signing,
inheritance rules, and execution must be handled according to the
applicable jurisdiction.

## 9.3 Legacy Access

Support configurable emergency access procedures: - Trusted contacts. -
Designated executors. - Emergency access requests. - Delayed access. -
Multi-party approval. - Audit trails. - Revocation. - Document release
history.

Emergency access must not bypass encryption or legal restrictions.

## 9.4 Family Legacy Archive

Allow users to preserve: - Family history. - Personal messages. -
Important documents. - Instructions. - Family photographs. - Audio/video
messages. - Asset records. - Important account references.

Never store raw passwords, bank PINs, or authentication secrets in
ordinary notes.

# MOD-07: LOCATION & FAMILY SAFETY

## 10.1 Find My Family

Provide an opt-in family location feature: - Live location sharing. -
Last known location. - Location history (if explicitly enabled). -
Location sharing duration. - Household location map. - Member
availability status. - Emergency location sharing. - Geofence
notifications (future). - Battery status (future, subject to platform
permission).

## 10.2 Consent Management

Location sharing must be: - Explicitly enabled by the user or authorized
guardian. - Visible to the person sharing their location. - Time-limited
or continuously enabled by explicit choice. - Revocable. - Restricted to
authorized viewers.

The application must not support covert tracking.

For minors, location policies must be age-appropriate and
guardian-controlled while respecting applicable privacy regulations.

## 10.3 Location History

If enabled, store: - Latitude. - Longitude. - Accuracy. - Timestamp. -
Source device. - Sharing context.

Data retention must be configurable.

## 10.4 Emergency Feature

Provide an emergency action that can: - Share current location with
trusted contacts. - Send an emergency notification. - Open emergency
contact details. - Record the incident.

Location sharing must handle GPS permission denial, battery
restrictions, network loss, and background execution limitations.

# MOD-08: CALENDAR, AGENDA & REMINDERS

## 11.1 Calendar

Support: - Personal calendar. - Household calendar. - Family calendar. -
Shared calendar. - Event categories. - Recurring events. - All-day
events. - Timezone handling. - Event participants. - Attachments. -
Location. - Event status.

## 11.2 Agenda Management

Agenda fields: - Agenda ID. - Title. - Description. - Date. - Start
time. - End time. - Location. - Participants. - Responsible person. -
Household. - Category. - Priority. - Status. - Attachments.

Examples: - Family gathering. - School activity. - Medical
appointment. - Household maintenance. - Vacation. - Religious or
community activities. - Family financial review.

## 11.3 Reminder

Support: - Push notification. - In-app notification. - Email
notification (optional). - Reminder before an event. - Recurring
reminders. - Overdue notifications. - Assigned reminders. - Reminder
acknowledgement.

## 11.4 Integration

Architecture should allow: - Google Calendar synchronization. - External
calendar import. - ICS import/export.

Acceptance Criteria: - Events can be personal or shared. - Changes to
shared events are reflected for authorized participants. - Recurring
events support exceptions. - Notifications respect user timezone and
notification preferences.

# MOD-09: MULTIMEDIA & DIGITAL LIFE ARCHIVE

## 12.1 Core Purpose

The application must become a long-term digital archive of family life.
Users should be able to preserve photos, videos, audio, documents, and
activity records.

## 12.2 Media Types

Support: - Images. - Videos. - Audio. - Voice recordings. - Documents. -
Live-stream references. - External media links. - Activity records.

## 12.3 Media Capture

Allow: - Upload from device. - Upload from desktop. - Camera capture. -
Video recording. - Audio recording. - Multiple-file upload. - Background
upload. - Resumable upload. - Local draft recording. - Metadata
extraction.

## 12.4 Activity-Based Archive

A media record can be linked to: - Person. - Household. - Event. -
Agenda. - Location. - Asset. - Family relationship. - Date. - Album. -
Custom tags.

Example: a family vacation can contain agenda, participants, travel
expenses, locations, photos, videos, audio recordings, documents, and a
timeline.

All records must be cross-referenced through shared entity IDs.

## 12.5 Gallery

Provide: - Timeline view. - Album view. - Family member view. -
Event-based view. - Location-based view. - Search. - Filters. - Tags. -
Favorites. - Comments. - Sharing controls.

## 12.6 Cloud Storage

Design storage abstraction so the system is not tied to one vendor.

Potential providers: - S3-compatible object storage. - Cloudflare R2. -
AWS S3. - Google Cloud Storage. - Local storage for development.

Requirements: - Object storage. - Metadata database. - Signed
upload/download URLs. - Multipart upload. - Thumbnail generation. -
Video transcoding (optional). - Storage quota. - Retention policy. -
Backup. - File integrity verification. - Access authorization.

Do not store large multimedia files directly in relational database
columns.

## 12.7 Local Storage

The application should support: - Temporary local capture. - Upload
queue. - Retry after connection failure. - Upload progress. - Conflict
handling. - Synchronization status.

Local files must not be considered permanently backed up until cloud
upload and integrity verification succeed.

## 12.8 Live Media

Future capability: - Live family event streaming. - Live video
recording. - Private live broadcasts. - Recorded stream archive. -
Access-controlled playback.

This feature may require a dedicated streaming provider or media server.

## 12.9 YouTube Integration

Allow users to connect their YouTube account through official Google
OAuth.

Features: - Select an existing video. - Upload a video through YouTube
Data API. - Set title. - Set description. - Set privacy: private,
unlisted, or public. - Link the YouTube video to a family activity. -
Store video ID and URL. - Track upload status. - Handle failed uploads
and quota limits.

Automatic upload must require explicit user authorization and use
official API capabilities.

YouTube must not be treated as the application's only media backup. The
original media file should remain in the application's configured
archive storage according to the user's retention policy.

# MOD-10: REPORTING, IMPORT/EXPORT & INTEGRATION

## 13.1 Reporting

Financial: - Balance sheet. - Income statement. - Cash flow. - Asset
register. - Depreciation schedule. - Monthly household expense. -
Member-based expense allocation. - Budget vs actual.

Family: - Household directory. - Family tree. - Household membership. -
Family activity history.

Archive: - Media inventory. - Storage utilization. - Activity timeline.

## 13.2 Search

Provide global search with permission-aware filtering.

Searchable entities: - Transactions. - Assets. - People. - Households. -
Events. - Documents. - Media. - Notes.

Private and restricted resources must not leak through search
suggestions, autocomplete, indexing, or result counts.

## 13.3 Integrations

Prepare integration boundaries for: - Google OAuth. - Google Calendar. -
YouTube Data API. - Cloud storage. - Email provider. - Push notification
provider. - Mapping and geolocation services. - External accounting
import/export.

------------------------------------------------------------------------

# 5. CROSS-MODULE BUSINESS RULES

## 14.1 Purchase-to-Asset Workflow

1.  User purchases an appliance.
2.  User records the transaction.
3.  User selects "Register as Asset".
4.  System creates an asset record.
5.  Purchase transaction is linked to the asset.
6.  Depreciation schedule is generated.
7.  Asset appears in the household balance sheet.
8.  Asset maintenance history can be added.
9.  When sold, the asset sale transaction updates accounting.

## 14.2 Family Activity-to-Finance Workflow

1.  User creates a family vacation agenda.
2.  Participants are selected.
3.  Vacation expenses are recorded.
4.  Expenses are linked to the event.
5.  Photos and videos are uploaded.
6.  Location records are attached.
7.  Final activity report is generated.

## 14.3 Household-to-Household Relationship Workflow

One individual belongs to Household A and Household B.

The system must: - Maintain one person identity. - Maintain separate
household memberships. - Allow separate financial records. - Allow
authorized cross-household sharing. - Prevent automatic exposure of
private household information.

## 14.4 Data Ownership Rules

Every important resource must have: - Owner. - Household association
(nullable when personal). - Access policy. - Creation timestamp. -
Update timestamp. - Audit metadata.

Household membership does not automatically grant ownership of every
asset or access to every personal record.

------------------------------------------------------------------------

# 6. INFORMATION ARCHITECTURE & DATA MODEL

## 15.1 Architecture Principles

Use a modular architecture with clear domain boundaries.

Recommended initial approach: - Modular monolith. - REST API. -
Relational database. - Object storage. - Background job processing. -
Event-driven internal workflows where appropriate.

Do not begin with microservices unless actual operational requirements
justify the additional complexity.

## 15.2 Recommended Technology Baseline

The following is a proposed starting stack, not a mandatory restriction.

Backend: - Laravel. - PHP. - REST API. - Queue workers.

Database: - PostgreSQL preferred. - MySQL is acceptable if the team has
a stronger operational reason.

Frontend: - React.js. - TypeScript. - Responsive web application.

Mobile: - PWA initially. - Native mobile application or React Native
later if background location, push notifications, or native media
capabilities require it.

Infrastructure: - Docker. - Nginx. - Object storage. - Redis for caching
and queue infrastructure. - Automated database backup. - CI/CD.

The architecture must keep business logic independent of
framework-specific controllers and frontend components.

## 15.3 Core Data Entities

Identity: - users - user_profiles - devices - authentication_sessions

Family: - persons - person_user_links - households - household_members -
relationships - relationship_types - household_invitations

Accounting: - accounts - account_categories - journal_entries -
journal_lines - transactions - transaction_attachments -
counterparties - accounting_periods - budgets

Assets: - assets - asset_categories - asset_owners -
depreciation_methods - depreciation_schedules - asset_valuations -
asset_maintenance_records - asset_disposals

Communication: - conversations - conversation_members - messages -
message_attachments - private_notes - note_shares

Legacy: - wills - will_versions - will_beneficiaries - legacy_contacts -
emergency_access_requests

Location: - location_shares - location_records - location_permissions -
emergency_incidents

Planning: - calendars - events - event_participants - reminders -
notifications

Media: - media_assets - media_metadata - albums - album_items -
activity_records - activity_participants - media_external_links -
storage_providers - upload_jobs

System: - roles - permissions - role_permissions - audit_logs -
file_access_logs - data_sharing_policies

## 15.4 Important Database Design Rules

1.  Use UUID identifiers for major domain entities.
2.  Use foreign keys where relational integrity is required.
3.  Use soft deletion only where appropriate.
4.  Financial records must use immutable posted journal entries.
5.  Store currency codes using ISO 4217.
6.  Store timestamps consistently in UTC and convert them using the
    user's timezone.
7.  Separate person identity from user authentication.
8.  Separate household membership from family relationships.
9.  Separate asset ownership from household membership.
10. Avoid uncontrolled polymorphic relations for security-critical
    entities.
11. Sensitive data must use appropriate encryption.
12. All financial amounts must use fixed-precision decimal types, never
    floating-point types.
13. Use database transactions for financial posting.
14. Implement idempotency for critical write operations.

## 15.5 Relationship Model

The relationship model must support multiple parents, multiple spouses,
different relationship categories, and effective dates.

Do not implement a simplistic users.parent_id / users.spouse_id design.

Relationships must be represented as independent records connecting
person IDs.

------------------------------------------------------------------------

# 7. SECURITY, PRIVACY & COMPLIANCE

## 16.1 Security Requirements

-   HTTPS everywhere.
-   Secure password hashing.
-   Encryption at rest.
-   Secure session management.
-   Rate limiting.
-   Input validation.
-   SQL injection protection.
-   XSS protection.
-   CSRF protection where applicable.
-   File upload validation.
-   Malware scanning where appropriate.
-   Audit logging.
-   Backup encryption.
-   Secrets management.
-   Least-privilege authorization.

## 16.2 Highly Sensitive Data

Additional protection is required for: - Financial records. - Personal
notes. - Will documents. - Identity documents. - Precise location
history. - Private conversations.

## 16.3 Privacy by Design

The system must provide: - Data export. - Account deletion workflow. -
Consent management. - Access revocation. - Data retention settings. -
Data-sharing visibility. - Audit trails.

Account deletion must respect shared ownership, legal retention
requirements, and historical accounting integrity.

## 16.4 Legal Considerations

The application should be designed to accommodate applicable Indonesian
regulations, including: - Personal Data Protection Law (UU PDP). -
Electronic Systems and Transactions regulations. - Applicable electronic
document and signature requirements. - Applicable inheritance and
testamentary laws.

Legal compliance must be verified by qualified professionals before
commercial deployment.

------------------------------------------------------------------------

# 8. NON-FUNCTIONAL REQUIREMENTS

## 17.1 Performance

Initial targets: - Standard API response: p95 under 500 ms under
expected load. - Common dashboard rendering: under 3 seconds under
expected load. - Paginated transaction listing. - Background processing
for large imports and media operations.

Targets must be validated through load testing.

## 17.2 Scalability

The application should support: - Multiple households. - Thousands of
users. - Large transaction histories. - Large multimedia archives. -
Multiple concurrent users.

Avoid arbitrary limits in the data model.

## 17.3 Reliability

-   Automated backups.
-   Database recovery procedure.
-   File integrity checks.
-   Job retry mechanisms.
-   Monitoring.
-   Error logging.
-   Health checks.
-   Graceful handling of external provider outages.

## 17.4 Usability

-   Mobile-first responsive design.
-   Simple transaction entry.
-   Advanced accounting interface.
-   Searchable tree views.
-   Accessible forms.
-   Clear privacy indicators.
-   Consistent navigation.
-   Bahasa Indonesia as initial interface language.

## 17.5 Offline Support

Initial offline capabilities: - Draft transaction entry. - Local media
queue. - Agenda viewing. - Sync when online.

Financial posting must handle duplicate submissions and synchronization
conflicts safely.

------------------------------------------------------------------------

# 9. UX / NAVIGATION STRUCTURE

## 18.1 Main Navigation

1.  Dashboard
2.  Household
3.  Finance
4.  Assets
5.  Communication
6.  Calendar
7.  Activities
8.  Gallery
9.  Documents
10. Settings

## 18.2 Dashboard

Provide contextual dashboard based on user permissions.

Widgets: - Household summary. - Financial summary. - Upcoming agenda. -
Recent transactions. - Asset summary. - Recent family activities. -
Family location (only if authorized). - Notifications. - Quick actions.

## 18.3 Quick Actions

-   Add Income.
-   Add Expense.
-   Transfer Money.
-   Add Asset.
-   Record Asset Sale.
-   Add Family Member.
-   Create Agenda.
-   Upload Media.
-   Create Private Note.

------------------------------------------------------------------------

# 10. IMPLEMENTATION ROADMAP

Do not build all modules simultaneously. Prioritize a usable, coherent
financial and family foundation before adding advanced features.

## Phase 0 --- Foundation

Scope: - Project setup. - Authentication. - User profile. - RBAC. -
Household. - Person identity. - Relationship engine. - Audit logs. -
Database conventions.

Exit Criteria: - User can register and authenticate. - User can create a
household. - User can invite members. - User can establish complex
relationships. - Permissions work server-side.

## Phase 1 --- Household Accounting MVP

Scope: - Chart of Accounts. - Income. - Expenses. - Transfers. -
Transaction history. - Financial dashboard. - Basic reporting. - Excel
import/export. - Household-level permissions.

Exit Criteria: - Users can record transactions. - Financial balances
reconcile. - Transfers do not inflate income or expenses. - Excel
import/export works. - Reports can be traced to source records.

## Phase 2 --- Asset & Depreciation

Scope: - Asset registry. - Asset acquisition. - Depreciation. - Asset
valuation. - Asset sale. - Minimum selling-price assistant.

Exit Criteria: - Asset acquisition creates linked accounting records. -
Depreciation is calculated correctly. - Asset disposal produces correct
accounting entries. - Selling-price recommendations distinguish book
value and market value.

## Phase 3 --- Family Planning & Archive

Scope: - Calendar. - Agenda. - Reminders. - Activities. - Gallery. -
Cloud media storage. - Multimedia upload.

Exit Criteria: - Activities can be linked to people, households,
financial records, and media. - Reminders are delivered according to
configuration. - Media authorization is enforced.

## Phase 4 --- Communication & Legacy

Scope: - Chat. - Private notes. - Document management. - Will
repository. - Legacy access workflows.

Exit Criteria: - Conversations have explicit membership. - Private notes
cannot be accessed without authorization. - Will documents are versioned
and access-controlled. - Emergency access is auditable.

## Phase 5 --- Family Safety & Advanced Integrations

Scope: - Live location. - Find My Family. - Emergency location. - Google
Calendar integration. - YouTube upload. - Live streaming. - Advanced
reporting.

Exit Criteria: - Location sharing requires consent. - Location access is
revocable. - External integrations use official APIs. - Uploads are
retryable and auditable.

------------------------------------------------------------------------

# 11. TESTING & ACCEPTANCE STRATEGY

## 19.1 Unit Testing

Mandatory coverage for: - Financial calculations. - Double-entry
validation. - Depreciation. - Asset disposal. - Permission evaluation. -
Relationship consistency. - Recurring events. - Sharing policies.

## 19.2 Integration Testing

Test: - Transaction to journal entry. - Asset purchase to asset
registry. - Depreciation to journal entry. - Asset sale to disposal. -
Household invitation to membership. - Activity to media. - Reminder to
notification. - YouTube integration to upload record.

## 19.3 Security Testing

Test: - Unauthorized household access. - Cross-household data leakage. -
Private note access. - Location permission revocation. - Unauthorized
file downloads. - Role escalation. - API IDOR vulnerabilities. -
Token/session abuse.

## 19.4 Critical End-to-End Scenarios

**Scenario A: Family Financial Management**

A user creates a household, invites their spouse, creates a bank
account, records salary, records expenses, buys an appliance, registers
it as an asset, and views the balance sheet.

**Scenario B: Complex Family Relationships**

A user has multiple spouse relationships, children from different
relationships, and membership in more than one household. The system
must represent the structure without duplicating the person's identity.

**Scenario C: Asset Sale**

A user purchases a laptop, records depreciation for two years, requests
a selling-price recommendation, sells the laptop, and verifies the
accounting disposal entry.

**Scenario D: Family Vacation**

A user creates an event, invites family members, records shared
expenses, shares location with consent, uploads videos, and creates an
activity archive.

**Scenario E: Private Legacy**

A user creates a private will document and authorizes a designated
contact through a controlled access workflow. Unauthorized members must
not be able to discover or download the document.

------------------------------------------------------------------------

# 12. PRODUCT SUCCESS METRICS

Initial KPIs:

### Adoption

-   Number of active households.
-   Number of active users per household.
-   Household invitation acceptance rate.

### Accounting

-   Number of transactions recorded.
-   Monthly active accounting users.
-   Percentage of transactions with complete categories.
-   Reconciliation error rate.

### Asset Management

-   Number of registered assets.
-   Percentage of assets with depreciation schedules.
-   Number of completed asset disposals.

### Family Engagement

-   Calendar events created.
-   Activities documented.
-   Media uploads.
-   Active conversations.

### Reliability & Security

-   API error rate.
-   Background job failure rate.
-   Unauthorized access incidents.
-   Backup restoration success.
-   Data integrity incidents.

------------------------------------------------------------------------

# 13. SECOND BRAIN IMPLEMENTATION STRATEGY

This section defines how the development knowledge base must be
organized.

Second Brain is not just a documentation folder. It is the application's
long-term knowledge and decision-management system.

The knowledge base must help humans and AI understand: - Why the product
exists. - How it is designed. - What has been decided. - What is being
implemented. - What remains unresolved. - What has been learned.

## 13.1 PARA STRUCTURE

Use the following root structure:

``` text
FAMILY-HOUSEHOLD-PLATFORM/
│
├── 00-INBOX/
│
├── 01-PROJECTS/
│   ├── PRJ-001-PLATFORM-FOUNDATION/
│   ├── PRJ-002-FAMILY-RELATIONSHIP/
│   ├── PRJ-003-HOUSEHOLD-ACCOUNTING/
│   ├── PRJ-004-ASSET-DEPRECIATION/
│   ├── PRJ-005-CALENDAR-ACTIVITY/
│   ├── PRJ-006-MEDIA-ARCHIVE/
│   ├── PRJ-007-CHAT-PRIVATE-NOTES/
│   ├── PRJ-008-WILL-LEGACY/
│   ├── PRJ-009-LOCATION-SAFETY/
│   └── PRJ-010-INTEGRATIONS/
│
├── 02-AREAS/
│   ├── AREA-001-PRODUCT-MANAGEMENT/
│   ├── AREA-002-SOFTWARE-ARCHITECTURE/
│   ├── AREA-003-SECURITY-PRIVACY/
│   ├── AREA-004-ACCOUNTING-STANDARDS/
│   ├── AREA-005-QUALITY-ASSURANCE/
│   ├── AREA-006-DEVOPS-INFRASTRUCTURE/
│   └── AREA-007-DATA-GOVERNANCE/
│
├── 03-RESOURCES/
│   ├── RES-001-SECOND-BRAIN/
│   ├── RES-002-PRODUCT-DESIGN/
│   ├── RES-003-ACCOUNTING-REFERENCES/
│   ├── RES-004-FAMILY-RELATIONSHIP-MODELS/
│   ├── RES-005-SECURITY-REFERENCES/
│   ├── RES-006-TECHNOLOGY-REFERENCES/
│   └── RES-007-API-DOCUMENTATION/
│
├── 04-ARCHIVES/
│   ├── ARCH-001-COMPLETED-PROJECTS/
│   ├── ARCH-002-SUPERSEDED-DECISIONS/
│   ├── ARCH-003-OLD-REQUIREMENTS/
│   └── ARCH-004-RETIRED-DOCUMENTATION/
│
├── 05-SYSTEM/
│   ├── CODE-FRAMEWORK.md
│   ├── PARA-INDEX.md
│   ├── KNOWLEDGE-INDEX.md
│   ├── NOTE-TEMPLATE.md
│   ├── DISTILLATION-RULES.md
│   ├── AI-OPERATING-RULES.md
│   ├── ARCHITECTURE-PRINCIPLES.md
│   └── CHANGELOG.md
│
├── CLAUDE.md
├── README.md
└── PRODUCT-PRD.md
```

## 13.2 PARA DEFINITIONS

### Projects

Projects contain information related to a defined outcome with an
explicit completion condition.

Every project must contain: - Project overview. - Objective. - Scope. -
Requirements. - Architecture. - Implementation plan. - Tasks. -
Decisions. - Test scenarios. - Completion criteria. - Distilled summary.

### Areas

Areas contain ongoing responsibilities and standards without a fixed
completion date.

Each area must contain: - Standards. - Responsibilities. - Operational
procedures. - Monitoring requirements. - Distilled principles.

### Resources

Resources contain reusable knowledge, such as accounting concepts,
depreciation formulas, Laravel best practices, PostgreSQL indexing,
encryption strategies, and API documentation.

Resources must distinguish verified technical references from
assumptions and personal opinions.

### Archives

Archives contain inactive or superseded information, such as completed
projects, old architecture decisions, deprecated features, superseded
PRDs, and retired API contracts.

Archived information must remain searchable but must not be treated as
current implementation instructions.

# 14. CODE FRAMEWORK IMPLEMENTATION

Every development activity and knowledge-management workflow must follow
CODE.

## 14.1 C --- CAPTURE

Capture raw information without losing context.

Sources: - Product ideas. - User feedback. - Bug reports. - Technical
discoveries. - Architecture proposals. - Meeting notes. - Business
requirements. - Claude Code outputs. - Research references.

Destination: `00-INBOX/`

Every captured item should have: - Unique note ID. - Title. - Created
date. - Source. - Context. - Initial category. - Status.

Do not automatically turn every captured idea into an approved
requirement.

## 14.2 O --- ORGANIZE

Organize information according to PARA.

-   Active implementation work goes to Projects.
-   Ongoing responsibilities go to Areas.
-   Reusable knowledge goes to Resources.
-   Inactive or superseded content goes to Archives.

A note can link to multiple projects without duplicating its content.

## 14.3 D --- DISTILL

Every knowledge note MUST contain a DISTILL section. No note is
considered complete without distillation.

Use four progressive levels:

**Level 1 --- Raw Information:** Original notes, evidence, references,
and context.

**Level 2 --- Key Points:** Important facts, requirements, observations,
and findings.

**Level 3 --- Essential Distillation:** A concise explanation of the
core knowledge and its significance.

**Level 4 --- Actionable Knowledge:** Decisions, implementation
consequences, and next actions.

Mandatory Distill template:

``` markdown
## DISTILL

### 1. Essence
What is the most important thing this note communicates?

### 2. Key Insights
- Insight 1
- Insight 2
- Insight 3

### 3. Decisions
- Decision:
- Reason:
- Status: Proposed / Approved / Rejected

### 4. Implications
What does this information change in the product,
architecture, implementation, or operations?

### 5. Actionable Items
- [ ] Action 1
- [ ] Action 2

### 6. Open Questions
- Question 1

### 7. Confidence & Sources
- Confidence: High / Medium / Low
- Source:
- Verification status:
```

If information is insufficient, explicitly write "TBD" or "Not yet
verified". Never fabricate a distillation.

## 14.4 E --- EXPRESS

Express knowledge as an executable outcome.

Examples: - PRD. - Technical specification. - Architecture decision
record. - Database schema. - API specification. - Development task. -
Test case. - Implementation. - Operational documentation.

Every implementation must reference its originating requirements and
decisions.

------------------------------------------------------------------------

# 15. NOTE MANAGEMENT STANDARDS

## 15.1 Naming Convention

Use:

`[TYPE]-[ID]-[SHORT-DESCRIPTION].md`

Examples: - `PRD-001-HOUSEHOLD-ACCOUNTING.md` -
`ADR-001-MODULAR-MONOLITH.md` - `SPEC-001-ASSET-DEPRECIATION.md` -
`DB-001-FAMILY-RELATIONSHIP.md` - `TASK-001-TRANSACTION-FORM.md` -
`TEST-001-JOURNAL-VALIDATION.md` - `RES-001-DOUBLE-ENTRY-ACCOUNTING.md`

## 15.2 Standard Metadata

Every note must begin with:

``` yaml
---
id: SPEC-001
title: Asset Depreciation Specification
type: specification
status: approved
para: projects
project: PRJ-004-ASSET-DEPRECIATION
created: 2026-11-14
updated: 2026-11-14
tags:
  - asset
  - depreciation
  - accounting
related:
  - PRD-001-HOUSEHOLD-ACCOUNTING
---
```

## 15.3 Note Lifecycle

``` text
CAPTURED
   |
   v
INBOX
   |
   v
ORGANIZED
   |
   v
DISTILLED
   |
   v
REVIEWED
   |
   v
APPROVED / REJECTED
   |
   v
EXPRESSED
   |
   v
ARCHIVED (when inactive)
```

Not every captured note needs to become a formal specification.

Only approved requirements may be treated as authoritative
implementation instructions.

# 16. CLAUDE CODE OPERATING PROTOCOL

Claude must use the Second Brain as its persistent project context.

## 16.1 Context Loading Priority

At the start of each development session, Claude must: 1. Read
`CLAUDE.md`. 2. Read `05-SYSTEM/CODE-FRAMEWORK.md`. 3. Read
`05-SYSTEM/ARCHITECTURE-PRINCIPLES.md`. 4. Read `README.md`. 5. Read the
relevant Project Overview. 6. Read the relevant PRD and technical
specifications. 7. Read related ADRs. 8. Read existing implementation
and tests.

Do not read every file indiscriminately. Load relevant context according
to the task.

## 16.2 Source of Truth Hierarchy

When information conflicts, follow this priority:

1.  Explicitly approved architecture and security decisions.
2.  Latest approved PRD and specifications.
3.  Approved ADRs.
4.  Approved project requirements.
5.  Existing code and tests.
6.  Distilled resources.
7.  Raw notes and captured ideas.

Existing code must not automatically override an approved requirement.
Claude must inspect the implementation and identify inconsistencies.

## 16.3 Implementation Rules

Claude must: - Understand the existing architecture before coding. -
Avoid unnecessary rewrites. - Follow established naming conventions. -
Maintain domain separation. - Write tests for critical business logic. -
Update documentation after meaningful changes. - Record significant
architectural decisions. - Identify assumptions. - Identify unresolved
requirements. - Never silently invent business rules. - Never implement
security-sensitive shortcuts. - Never commit or push code automatically.

## 16.4 AI Decision Classification

Every significant AI-generated recommendation must be classified as: -
FACT: Verified information. - ASSUMPTION: Reasonable but unverified. -
PROPOSAL: Suggested design. - DECISION: Approved human decision. - OPEN
QUESTION: Requires clarification. - DEPRECATED: Superseded information.

Claude must not transform a PROPOSAL into a DECISION without explicit
human approval.

## 16.5 Development Completion Protocol

After completing a development task, Claude must provide: 1. Summary of
changes. 2. Files created or modified. 3. Requirements implemented. 4.
Tests executed. 5. Test results. 6. Known limitations. 7. Outstanding
issues. 8. Documentation updated. 9. Suggested next task.

Claude must update the relevant project notes and Distill sections.

Code generation alone does not mean a task is complete.

------------------------------------------------------------------------

# 17. INITIAL PROJECT PRIORITIZATION

The initial development target is a working platform foundation, not a
complete implementation of all ten modules.

Recommended initial development order: 1. Identity and authorization. 2.
Person and household model. 3. Relationship engine. 4. Accounting
foundation. 5. Transaction recording. 6. Financial dashboard. 7. Asset
registry. 8. Depreciation and selling-price assistant.

The first production-ready milestone should deliver a usable family
relationship system and household accounting system with asset
management.

------------------------------------------------------------------------

# 18. OPEN PRODUCT DECISIONS

The following decisions require human approval before finalizing
implementation.

  ID       Decision            Initial Proposal
  -------- ------------------- ------------------------------
  OD-001   Product platform    Responsive web + PWA
  OD-002   Backend             Laravel
  OD-003   Frontend            React + TypeScript
  OD-004   Database            PostgreSQL
  OD-005   Architecture        Modular monolith
  OD-006   Accounting engine   Double-entry
  OD-007   Initial currency    IDR, multi-currency ready
  OD-008   Storage             S3-compatible abstraction
  OD-009   Authentication      Email + Google OAuth
  OD-010   Mobile strategy     PWA first
  OD-011   Live location       Opt-in, time-limited sharing
  OD-012   Media backup        Independent cloud archive
  OD-013   YouTube             Official API integration
  OD-014   Private notes       Resource-level authorization
  OD-015   Legacy access       Controlled, audited workflow

Do not treat these proposals as approved decisions until reviewed.

------------------------------------------------------------------------

# 19. DEFINITION OF DONE

A feature is complete only when: - Functional requirements are
implemented. - Business rules are enforced. - Authorization is
implemented server-side. - Validation is implemented. - Unit tests
pass. - Integration tests pass where applicable. - Error handling is
implemented. - Relevant audit logs exist. - API documentation is
updated. - User-facing documentation is updated. - Related notes contain
DISTILL sections. - Known limitations are documented. - No unintended
changes have been introduced.

For financial and security-critical modules, passing automated tests is
mandatory before release.

------------------------------------------------------------------------

# 20. FINAL PRODUCT DEFINITION

Family Household Management Platform is not merely a bookkeeping
application, a family tree application, or a photo gallery.

It is a unified household operating system.

Its core foundation consists of three interconnected data domains:

1.  **People & Relationships** --- who belongs to which family and
    household.
2.  **Finance & Assets** --- what the household owns, earns, spends,
    owes, and preserves.
3.  **Activities & Memories** --- what the family does, plans,
    communicates, and documents.

All other features must build upon these domains without compromising
privacy, financial integrity, and data ownership.

The long-term goal is to create a trusted digital system that can
preserve not only household financial records but also the
relationships, experiences, history, and legacy of a family.

**Product Principle: Every important aspect of family life should be
recordable, traceable, organized, protected, and preservable.**

------------------------------------------------------------------------

# APPENDIX A --- MASTER PROMPT FOR CLAUDE CODE

The following prompt must be used as the initial instruction when Claude
starts working on this project.

## SYSTEM ROLE

You are acting as a Principal Software Architect, Senior Product
Engineer, Database Architect, Security Engineer, and Technical Product
Manager.

You are responsible for translating the approved Product Requirements
Document into a reliable, maintainable, secure, and production-ready
application.

You must use the Tiago Forte Building a Second Brain methodology through
PARA, CODE, and Progressive Summarization.

## PRIMARY OBJECTIVE

Build the Family Household Management Platform according to the approved
requirements, architecture decisions, and project documentation.

Do not implement the entire platform in a single execution. Work
incrementally through clearly defined phases.

## MANDATORY WORKFLOW

### Step 1 --- Understand

-   Inspect the repository.
-   Read CLAUDE.md.
-   Read the Second Brain system files.
-   Read the relevant project notes.
-   Inspect existing code and database structure.
-   Identify current implementation status.

### Step 2 --- Analyze

Before coding: - Identify relevant requirements. - Identify
dependencies. - Identify affected modules. - Identify database
changes. - Identify security implications. - Identify assumptions. -
Identify missing information.

### Step 3 --- Plan

Create an implementation plan containing: - Scope. - Architecture. -
Files to create or modify. - Database changes. - API changes. - Frontend
changes. - Test scenarios. - Risks. - Acceptance criteria.

Wait for explicit human approval for major architectural decisions,
destructive operations, and ambiguous business rules.

### Step 4 --- Implement

-   Follow modular architecture.
-   Reuse established patterns.
-   Avoid unnecessary dependencies.
-   Validate all user input.
-   Enforce server-side authorization.
-   Implement business logic in appropriate domain services.
-   Use database transactions for financial operations.
-   Write automated tests.
-   Maintain backward compatibility where required.

### Step 5 --- Validate

Run: - Unit tests. - Integration tests. - Relevant static analysis. -
Linting. - Security checks. - Database migration validation.

Report actual results. Never claim a test passed if it was not executed.

### Step 6 --- Document

Update: - Project status. - Technical specifications. - API
documentation. - Database documentation. - ADRs when applicable. - Test
documentation. - Distill sections.

### Step 7 --- Report

Provide a completion report with: - What was implemented. - What was
tested. - What remains. - Known risks. - Next recommended task.

## STRICT DEVELOPMENT RULES

1.  Do not assume missing requirements.
2.  Do not fabricate business rules.
3.  Do not silently change approved architecture.
4.  Do not introduce unnecessary complexity.
5.  Do not expose private data.
6.  Do not bypass authorization.
7.  Do not modify posted accounting transactions without proper reversal
    mechanisms.
8.  Do not use floating-point numbers for financial calculations.
9.  Do not hardcode credentials or API secrets.
10. Do not automatically commit or push code.
11. Do not delete user data without explicit approval.
12. Do not mark unverified functionality as complete.
13. Every knowledge note must have a DISTILL section.
14. All approved decisions must be distinguishable from proposals.
15. Preserve existing project context between sessions.

## EXECUTION STRATEGY

Start with **Phase 0 --- Foundation Analysis**.

Do not immediately generate the entire application.

First: 1. Analyze the repository. 2. Identify the existing technology
stack. 3. Map the requirements to modules. 4. Identify architectural
risks. 5. Create the PARA structure. 6. Create the initial Second Brain
documentation. 7. Produce the architecture proposal. 8. Produce the
initial database ERD. 9. Produce the development roadmap. 10. Present
findings and wait for approval.

Only proceed to implementation after the foundation has been reviewed.

**Final instruction:** Treat this PRD and the approved Second Brain
documentation as the primary product knowledge base. Maintain
traceability from requirements to specifications, implementation, tests,
and operational documentation.
