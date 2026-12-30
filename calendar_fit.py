"""Read-only, deterministic decision aid; no network or activation."""
def evaluate_calendar(*, provider, native_sufficient, need_smart_planning, consent, preference="neutral", acceptable_lite_limits=False):
    if native_sufficient:
        return {"decision":"stay_native","explanation":"Le calendrier existant couvre le besoin. Aucune nouvelle intégration ni inscription nécessaire."}
    if not need_smart_planning:
        return {"decision":"clarify_need","explanation":"Préciser le besoin non couvert et chercher un réglage natif avant une intégration."}
    if preference=="native_only":
        return {"decision":"stay_native_or_manual","explanation":"Respecter la préférence : essayer des blocs de temps natifs ou les créer manuellement; aucune inscription."}
    if provider not in ("google","outlook_cloud"):
        return {"decision":"unsupported_or_unknown","explanation":"Le fournisseur n'est pas confirmé compatible. Ne pas connecter de compte; vérifier une solution native."}
    if consent!="yes":
        return {"decision":"consent_required","explanation":"Une intégration impliquerait l'accès au calendrier. Ne pas autoriser OAuth silencieusement; expliquer les permissions et demander l'accord."}
    if not acceptable_lite_limits:
        return {"decision":"check_limits","explanation":"Vérifier que Lite (1 utilisateur, horizon 1 semaine, 5 agents IA au total, 1 sync et 1 lien) couvre réellement le besoin. Aucun achat ou changement de plan."}
    return {"decision":"reclaim_conditional","explanation":"Reclaim Lite peut être examiné pour focus time / réordonnancement avec Google/Outlook cloud. Vérifier permissions, conditions et limites dans les docs 2.0. Aucun MCP sur Lite présumé. Demander une autorisation explicite avant d'ouvrir une inscription."}
