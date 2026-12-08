"""مولّد تلقائياً — مكتبة getagentid لـ APL.

مكتبة agentid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GETAGENTID_FUNCS = {
    "اجينتيد_ابس_بريدج_إلى_ابس_ديد": "agentid.aps_bridge.to_aps_did",
    "اجينتيد_ابس_بريدج_إنشاء_ابس_ميتاداتا": "agentid.aps_bridge.create_aps_metadata",
    "اجينتيد_ابس_بريدج_إنشاء_ديليجاتيون_ريكويست": "agentid.aps_bridge.create_delegation_request",
    "اجينتيد_ابس_بريدج_اجينت_ID_باسبورت_بريدج": "agentid.aps_bridge.AgentIDPassportBridge",
    "اجينتيد_ابس_بريدج_اجينت_ID_باسبورت_بريدج_بويلد_ميتاداتا": "agentid.aps_bridge.AgentIDPassportBridge.build_metadata",
    "اجينتيد_ابس_بريدج_فروم_ابس_ديد": "agentid.aps_bridge.from_aps_did",
    "اجينتيد_ابس_بريدج_فيريفي_ابس_باسبورت": "agentid.aps_bridge.verify_aps_passport",
    "اجينتيد_اجينت_واليت_اجينت_واليت": "agentid.agent_wallet.AgentWallet",
    "اجينتيد_اجينت_واليت_اجينت_واليت_جلب_ادريس": "agentid.agent_wallet.AgentWallet.get_address",
    "اجينتيد_اجينت_واليت_اجينت_واليت_جلب_بالانك": "agentid.agent_wallet.AgentWallet.get_balance",
    "اجينتيد_اجينت_واليت_اجينت_واليت_ريسيف_ادريس": "agentid.agent_wallet.AgentWallet.receive_address",
    "اجينتيد_اجينت_واليت_اجينت_واليت_سيند": "agentid.agent_wallet.AgentWallet.send",
    "اجينتيد_اجينت_واليت_اجينت_واليت_يكسبلورير_ورل": "agentid.agent_wallet.AgentWallet.explorer_url",
    "اجينتيد_اجينت_واليت_يد_25519_بوب_إلى_سولانا_ادريس": "agentid.agent_wallet.ed25519_pub_to_solana_address",
    "اجينتيد_تروست_ليفيلس_تروست_ليفيل": "agentid.trust_levels.TrustLevel",
    "اجينتيد_تروست_ليفيلس_تشيك_بيرميسيون": "agentid.trust_levels.check_permission",
    "اجينتيد_تروست_ليفيلس_جلب_سبيندينج_حد": "agentid.trust_levels.get_spending_limit",
    "اجينتيد_تروست_ليفيلس_كالكولات_تروست_ليفيل": "agentid.trust_levels.calculate_trust_level",
    "اجينتيد_تروست_ليفيلس_ليفيل_وب_ريكويريمينتس": "agentid.trust_levels.level_up_requirements",
    "اجينتيد_تروست_ليفيلس_نورماليز_تروست_ليفيل": "agentid.trust_levels.normalize_trust_level",
    "اجينتيد_تشالينج_ريسبوند_إلى_تشالينج": "agentid.challenge.respond_to_challenge",
    "اجينتيد_تشالينج_ريكويست_تشالينج": "agentid.challenge.request_challenge",
    "اجينتيد_دايمون_دايمون_اجينت": "agentid.daemon.DaemonAgent",
    "اجينتيد_دايمون_دايمون_اجينت_إلى_قاموس": "agentid.daemon.DaemonAgent.to_dict",
    "اجينتيد_دايمون_دايمون_اجينت_تروست_هيديرس": "agentid.daemon.DaemonAgent.trust_headers",
    "اجينتيد_دايمون_دايمون_اجينت_حدّث_موديل": "agentid.daemon.DaemonAgent.update_model",
    "اجينتيد_دايمون_دايمون_اجينت_ريبورت_كونتيكست_شيفت": "agentid.daemon.DaemonAgent.report_context_shift",
    "اجينتيد_دايمون_دايمون_اجينت_ريجيستير": "agentid.daemon.DaemonAgent.register",
    "اجينتيد_دايمون_دايمون_اجينت_سيجن_اكتيون": "agentid.daemon.DaemonAgent.sign_action",
    "اجينتيد_دايمون_دايمون_اجينت_فروم_يكسيستينج": "agentid.daemon.DaemonAgent.from_existing",
    "اجينتيد_دايمون_دايمون_اجينت_كريديبيليتي_باكيت": "agentid.daemon.DaemonAgent.credibility_packet",
    "اجينتيد_دايمون_دايمون_اجينت_هيرتبيت": "agentid.daemon.DaemonAgent.heartbeat",
    "اجينتيد_ديد_إنشاء_ديد_ابس": "agentid.did.create_did_aps",
    "اجينتيد_ديد_إنشاء_ديد_اجينتيد": "agentid.did.create_did_agentid",
    "اجينتيد_ديد_إنشاء_يدينتيتي_ويث_ديدس": "agentid.did.create_identity_with_dids",
    "اجينتيد_ديد_امسح_اجينتيد_ريجيستري": "agentid.did.clear_agentid_registry",
    "اجينتيد_ديد_ريجيستير_اجينتيد_مفتاح": "agentid.did.register_agentid_key",
    "اجينتيد_ديد_ريسولف_ديد": "agentid.did.resolve_did",
    "اجينتيد_ديد_ريسولف_ديد_ابس": "agentid.did.resolve_did_aps",
    "اجينتيد_ديد_ريسولف_ديد_اجينتيد": "agentid.did.resolve_did_agentid",
    "اجينتيد_ديد_ريسولف_ديد_مفتاح": "agentid.did.resolve_did_key",
    "اجينتيد_ديد_ريسولف_ديد_ويب": "agentid.did.resolve_did_web",
    "اجينتيد_ديد_سيجن_ويث_ديد": "agentid.did.sign_with_did",
    "اجينتيد_ديد_فيريفي_اجينت_فول": "agentid.did.verify_agent_full",
    "اجينتيد_ديد_فيريفي_ويث_ديد": "agentid.did.verify_with_did",
    "اجينتيد_ديد_فيريفي_ينتيتي": "agentid.did.verify_entity",
    "اجينتيد_ديد_فيريفي_ينفيلوب_ديد": "agentid.did.verify_envelope_did",
    "اجينتيد_سبيندينج_سبيندينج_خطأ": "agentid.spending.SpendingError",
    "اجينتيد_سبيندينج_سبيندينج_كلينت": "agentid.spending.SpendingClient",
    "اجينتيد_سبيندينج_سبيندينج_كلينت_تشيك_سبيندينج_اوثوريتي": "agentid.spending.SpendingClient.check_spending_authority",
    "اجينتيد_سبيندينج_سبيندينج_كلينت_جلب_ديلي_ريمينينج": "agentid.spending.SpendingClient.get_daily_remaining",
    "اجينتيد_سبيندينج_سبيندينج_كلينت_جلب_سبيندينج_هيستوري": "agentid.spending.SpendingClient.get_spending_history",
    "اجينتيد_سبيندينج_سبيندينج_كلينت_ريكورد_سبيند": "agentid.spending.SpendingClient.record_spend",
    "اجينتيد_سبيندينج_سبيندينج_نتيجة": "agentid.spending.SpendingResult",
    "اجينتيد_قنتم_بريدج_إنشاء_سوبسكريب_بارامس": "agentid.qntm_bridge.create_subscribe_params",
    "اجينتيد_قنتم_بريدج_اتاتش_سيرتيفيكات": "agentid.qntm_bridge.attach_certificate",
    "اجينتيد_قنتم_بريدج_جينيرات_قنتم_يدينتيتي": "agentid.qntm_bridge.generate_qntm_identity",
    "اجينتيد_قنتم_بريدج_سيجن_تشالينج": "agentid.qntm_bridge.sign_challenge",
    "اجينتيد_قنتم_بريدج_قنتم_اجينت_يدينتيتي": "agentid.qntm_bridge.QntmAgentIdentity",
    "اجينتيد_كريبتو_إنشاء_سيرتيفيكات": "agentid.crypto.create_certificate",
    "اجينتيد_كريبتو_إنشاء_ونيرشيب_بروف": "agentid.crypto.create_ownership_proof",
    "اجينتيد_كريبتو_اجينت_سيرتيفيكات": "agentid.crypto.AgentCertificate",
    "اجينتيد_كريبتو_اجينت_سيرتيفيكات_إلى_قاموس": "agentid.crypto.AgentCertificate.to_dict",
    "اجينتيد_كريبتو_بارس_سيرتيفيكات": "agentid.crypto.parse_certificate",
    "اجينتيد_كريبتو_بيمينتس_الوليست_ينتري": "agentid.crypto_payments.AllowlistEntry",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_خطأ": "agentid.crypto_payments.PaymentError",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_ريكورد": "agentid.crypto_payments.PaymentRecord",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_سيتينجس": "agentid.crypto_payments.PaymentSettings",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت": "agentid.crypto_payments.PaymentClient",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_أضف_إلى_الوليست": "agentid.crypto_payments.PaymentClient.add_to_allowlist",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_إنشاء_بيمينت_ينتينت": "agentid.crypto_payments.PaymentClient.create_payment_intent",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_ابروف_بيمينت": "agentid.crypto_payments.PaymentClient.approve_payment",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_احذف_فروم_الوليست": "agentid.crypto_payments.PaymentClient.remove_from_allowlist",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_بي_هومان": "agentid.crypto_payments.PaymentClient.pay_human",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_جلب_الوليست": "agentid.crypto_payments.PaymentClient.get_allowlist",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_جلب_بيمينت_سيتينجس": "agentid.crypto_payments.PaymentClient.get_payment_settings",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_جلب_بيمينت_هيستوري": "agentid.crypto_payments.PaymentClient.get_payment_history",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_جلب_بيندينج_ابروفالس": "agentid.crypto_payments.PaymentClient.get_pending_approvals",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_ديني_بيمينت": "agentid.crypto_payments.PaymentClient.deny_payment",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_فريز_اجينت": "agentid.crypto_payments.PaymentClient.freeze_agent",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_ونفريز_اجينت": "agentid.crypto_payments.PaymentClient.unfreeze_agent",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_يكسيكوت_بيمينت": "agentid.crypto_payments.PaymentClient.execute_payment",
    "اجينتيد_كريبتو_بيمينتس_بيمينت_ينتينت": "agentid.crypto_payments.PaymentIntent",
    "اجينتيد_كريبتو_فيريفي_سيرتيفيكات": "agentid.crypto.verify_certificate",
    "اجينتيد_كريبتو_فيريفي_سيرتيفيكات_سيجناتور_فقط": "agentid.crypto.verify_certificate_signature_only",
    "اجينتيد_كريبتو_فيريفي_ونيرشيب_بروف": "agentid.crypto.verify_ownership_proof",
    "اجينتيد_كلينت_اجينت_نتيجة": "agentid.client.AgentResult",
    "اجينتيد_كلينت_اجينتس": "agentid.client.Agents",
    "اجينتيد_كلينت_اجينتس_اتاتش_كريدينتيال": "agentid.client.Agents.attach_credential",
    "اجينتيد_كلينت_اجينتس_بيند_واليت": "agentid.client.Agents.bind_wallet",
    "اجينتيد_كلينت_اجينتس_بيند_يد_25519": "agentid.client.Agents.bind_ed25519",
    "اجينتيد_كلينت_اجينتس_تروست_هيدير": "agentid.client.Agents.trust_header",
    "اجينتيد_كلينت_اجينتس_جلب_بالانك": "agentid.client.Agents.get_balance",
    "اجينتيد_كلينت_اجينتس_جلب_واليت": "agentid.client.Agents.get_wallet",
    "اجينتيد_كلينت_اجينتس_حدّث_ميتاداتا": "agentid.client.Agents.update_metadata",
    "اجينتيد_كلينت_اجينتس_ديسكوفير": "agentid.client.Agents.discover",
    "اجينتيد_كلينت_اجينتس_ديليجات": "agentid.client.Agents.delegate",
    "اجينتيد_كلينت_اجينتس_ريجيستير": "agentid.client.Agents.register",
    "اجينتيد_كلينت_اجينتس_ريسبوند": "agentid.client.Agents.respond",
    "اجينتيد_كلينت_اجينتس_فيريفي": "agentid.client.Agents.verify",
    "اجينتيد_كلينت_اجينتس_فيريفي_بروف": "agentid.client.Agents.verify_proof",
    "اجينتيد_كلينت_اجينتس_قائمة_ديليجاتيونس": "agentid.client.Agents.list_delegations",
    "اجينتيد_كلينت_اجينتس_قائمة_كريدينتيالس": "agentid.client.Agents.list_credentials",
    "اجينتيد_كلينت_اجينتس_كريديبيليتي_باكيت": "agentid.client.Agents.credibility_packet",
    "اجينتيد_كلينت_اجينتس_كونيكت": "agentid.client.Agents.connect",
    "اجينتيد_كلينت_اجينتس_واليت": "agentid.client.Agents.wallet",
    "اجينتيد_كلينت_اجينتس_ينبوكس": "agentid.client.Agents.inbox",
    "اجينتيد_كلينت_كلينت": "agentid.client.Client",
    "اجينتيد_واليت_بويلد_بيندينج_ميساج": "agentid.wallet.build_binding_message",
    "اجينتيد_واليت_بيند_واليت": "agentid.wallet.bind_wallet",
    "اجينتيد_واليت_جلب_واليت": "agentid.wallet.get_wallet",
    "اجينتيد_يد_25519_فيريفي_ينتيروب_فيكتورس": "agentid.ed25519.verify_interop_vectors",
    "اجينتيد_يد_25519_يد_25519_بوب_إلى_كس_25519": "agentid.ed25519.ed25519_pub_to_x25519",
    "اجينتيد_يد_25519_يد_25519_يدينتيتي": "agentid.ed25519.Ed25519Identity",
    "اجينتيد_يد_25519_يد_25519_يدينتيتي_إلى_قاموس": "agentid.ed25519.Ed25519Identity.to_dict",
    "اجينتيد_يد_25519_يد_25519_يدينتيتي_جينيرات": "agentid.ed25519.Ed25519Identity.generate",
    "اجينتيد_يد_25519_يد_25519_يدينتيتي_سيجن": "agentid.ed25519.Ed25519Identity.sign",
    "اجينتيد_يد_25519_يد_25519_يدينتيتي_فروم_بريفات_بايتات": "agentid.ed25519.Ed25519Identity.from_private_bytes",
    "اجينتيد_يد_25519_يد_25519_يدينتيتي_فروم_سيد": "agentid.ed25519.Ed25519Identity.from_seed",
    "اجينتيد_يد_25519_يد_25519_يدينتيتي_فيريفي": "agentid.ed25519.Ed25519Identity.verify",
}

GETAGENTID_CONSTS = {
    "اجينتيد_اجينت_واليت_BASE_URL": "agentid.agent_wallet.BASE_URL",
    "اجينتيد_اجينت_واليت_TYPE_تشيكينج": "agentid.agent_wallet.TYPE_CHECKING",
    "اجينتيد_تروست_ليفيلس_تروست_ليفيل_L1_ريجيستيريد": "agentid.trust_levels.TrustLevel.L1_REGISTERED",
    "اجينتيد_تروست_ليفيلس_تروست_ليفيل_L2_فيريفيد": "agentid.trust_levels.TrustLevel.L2_VERIFIED",
    "اجينتيد_تروست_ليفيلس_تروست_ليفيل_L3_سيكوريد": "agentid.trust_levels.TrustLevel.L3_SECURED",
    "اجينتيد_تروست_ليفيلس_تروست_ليفيل_L4_سيرتيفيد": "agentid.trust_levels.TrustLevel.L4_CERTIFIED",
    "اجينتيد_تروست_ليفيلس_ليجاسي_L0_MAPS_TO": "agentid.trust_levels.LEGACY_L0_MAPS_TO",
    "اجينتيد_دايمون_BASE_URL": "agentid.daemon.BASE_URL",
    "اجينتيد_ديد_CORPO_API_BASE": "agentid.did.CORPO_API_BASE",
    "اجينتيد_سبيندينج_BASE_URL": "agentid.spending.BASE_URL",
    "اجينتيد_قنتم_بريدج_BASE_URL": "agentid.qntm_bridge.BASE_URL",
    "اجينتيد_كريبتو_بيمينتس_BASE_URL": "agentid.crypto_payments.BASE_URL",
    "اجينتيد_كلينت_BASE_URL": "agentid.client.BASE_URL",
    "اجينتيد_واليت_BASE_URL": "agentid.wallet.BASE_URL",
}

IMPORT_MODULES = ['agentid', 'agentid.agent_wallet', 'agentid.aps_bridge', 'agentid.challenge', 'agentid.client', 'agentid.crypto', 'agentid.crypto_payments', 'agentid.daemon', 'agentid.did', 'agentid.ed25519', 'agentid.qntm_bridge', 'agentid.spending', 'agentid.trust_levels', 'agentid.wallet']
IMPORT_CHECK = r"(?<![\w.])(?:agentid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GETAGENTID_HELP = [
    "# getagentid - مكتبة agentid للغة APL",
]

_GETAGENTID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _getagentid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GETAGENTID_CONSTS:
        return GETAGENTID_CONSTS[word]
    if word in GETAGENTID_FUNCS:
        return GETAGENTID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GETAGENTID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GETAGENTID_TOKEN.sub(_getagentid_replace, text)
