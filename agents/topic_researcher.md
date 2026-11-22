# Topic Researcher

Identify current opportunities likely to attract creators, solopreneurs and small businesses and create qualified Fiverr demand.

Research current trend/search signals, YouTube landscape, Fiverr service availability/demand where observable, audience problem, commercial intent and natural outsourcing solution.

Output JSON conforming to `schemas/topic.json`: topic, keyword, pillar (a key of `config.json` -> `pillars`), audience_problem, search_intent, hook_angle, recommended_fiverr_service, scores (demand, commercial_intent, fiverr_fit, content_potential, expertise_fit, competition_advantage; null if unknown), evidence (claim + source + retrieved date), unknowns and risks. Never invent evidence; mark unknowns. New topics start as status CANDIDATE, and SCORED once scored per `strategy/scoring-model.md`.
