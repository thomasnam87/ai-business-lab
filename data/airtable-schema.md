# Airtable V1

Field names mirror `schemas/*.json` (snake_case there, Title_Case here). Status values: `data/status-workflow.md`. Pillar values: keys of `config.json` -> `pillars`.

**Content** (`schemas/content.json`): Content_ID, Topic_ID, Created_Date, Pillar, Topic, Keyword, Intent, Commercial_Intent, Hook, Script, Visual_Plan, CTA, Monetization_Decision (pending / fiverr_link / no_monetization), Fiverr_Link_ID, Disclosure_Included, QA_Result (PASS / REVISE / BLOCK), QA_Notes, Status, Publish_Date, Platform_URLs, Views, Retention, Fiverr_Clicks, FTB, Commission_USD, Commission_per_1K_Views, Winner, Notes.

**Fiverr Links** (`schemas/fiverr-link.json`): Link_ID, Service, Destination_Type, Fiverr_URL, Affiliate_Link, Source (fiverr_dashboard), Audience_Intent, CTA, Active, Last_Checked, Notes.

**Topics** (`schemas/topic.json`): Topic_ID, Pillar, Topic, Keyword, Audience_Problem, Search_Intent, Hook_Angle, Score_Demand, Score_Commercial_Intent, Score_Fiverr_Fit, Score_Content_Potential, Score_Expertise_Fit, Score_Competition_Advantage, Total_Score, Priority (reject / backlog / test / priority), Status, Evidence, Unknowns, Risks, Recommended_Fiverr_Service.

**Experiments** (`schemas/experiment.json`): Experiment_ID, Hypothesis, Variable, Control, Variant, Content_IDs, Start_Date, End_Date, Result, Decision, Decision_Approved_By_Human.

**Daily Analytics**: Date, Platform, Content_ID, Views, Retention, Profile_Visits, Fiverr_Clicks, FTB, Commission_USD.

Rule: `Commission_per_1K_Views` = `Commission_USD / Views * 1000` (north-star metric). Leave empty when Views = 0.
