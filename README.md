# مكتبة getagentid للغة APL

مكتبة agentid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agentid`.

## التثبيت

```
عمار مكتبة تحميل getagentid
```

أو من داخل مشروعك:

```apl
استورد agentid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agentid`، فلازم تكون متسطبة:

```
pip install getagentid
```

## الكلمات اللي بتضيفها

**134 عنصراً عربياً** (الدوال: 120، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجينتيد_ابس_بريدج_إلى_ابس_ديد` | `agentid.aps_bridge.to_aps_did` | دالة |
| `اجينتيد_ابس_بريدج_إنشاء_ابس_ميتاداتا` | `agentid.aps_bridge.create_aps_metadata` | دالة |
| `اجينتيد_ابس_بريدج_إنشاء_ديليجاتيون_ريكويست` | `agentid.aps_bridge.create_delegation_request` | دالة |
| `اجينتيد_ابس_بريدج_اجينت_ID_باسبورت_بريدج` | `agentid.aps_bridge.AgentIDPassportBridge` | دالة |
| `اجينتيد_ابس_بريدج_اجينت_ID_باسبورت_بريدج_بويلد_ميتاداتا` | `agentid.aps_bridge.AgentIDPassportBridge.build_metadata` | دالة |
| `اجينتيد_ابس_بريدج_فروم_ابس_ديد` | `agentid.aps_bridge.from_aps_did` | دالة |
| `اجينتيد_ابس_بريدج_فيريفي_ابس_باسبورت` | `agentid.aps_bridge.verify_aps_passport` | دالة |
| `اجينتيد_اجينت_واليت_اجينت_واليت` | `agentid.agent_wallet.AgentWallet` | دالة |
| `اجينتيد_اجينت_واليت_اجينت_واليت_جلب_ادريس` | `agentid.agent_wallet.AgentWallet.get_address` | دالة |
| `اجينتيد_اجينت_واليت_اجينت_واليت_جلب_بالانك` | `agentid.agent_wallet.AgentWallet.get_balance` | دالة |
| `اجينتيد_اجينت_واليت_اجينت_واليت_ريسيف_ادريس` | `agentid.agent_wallet.AgentWallet.receive_address` | دالة |
| `اجينتيد_اجينت_واليت_اجينت_واليت_سيند` | `agentid.agent_wallet.AgentWallet.send` | دالة |
| `اجينتيد_اجينت_واليت_اجينت_واليت_يكسبلورير_ورل` | `agentid.agent_wallet.AgentWallet.explorer_url` | دالة |
| `اجينتيد_اجينت_واليت_يد_25519_بوب_إلى_سولانا_ادريس` | `agentid.agent_wallet.ed25519_pub_to_solana_address` | دالة |
| `اجينتيد_تروست_ليفيلس_تروست_ليفيل` | `agentid.trust_levels.TrustLevel` | دالة |
| `اجينتيد_تروست_ليفيلس_تشيك_بيرميسيون` | `agentid.trust_levels.check_permission` | دالة |
| `اجينتيد_تروست_ليفيلس_جلب_سبيندينج_حد` | `agentid.trust_levels.get_spending_limit` | دالة |
| `اجينتيد_تروست_ليفيلس_كالكولات_تروست_ليفيل` | `agentid.trust_levels.calculate_trust_level` | دالة |
| `اجينتيد_تروست_ليفيلس_ليفيل_وب_ريكويريمينتس` | `agentid.trust_levels.level_up_requirements` | دالة |
| `اجينتيد_تروست_ليفيلس_نورماليز_تروست_ليفيل` | `agentid.trust_levels.normalize_trust_level` | دالة |
| `اجينتيد_تشالينج_ريسبوند_إلى_تشالينج` | `agentid.challenge.respond_to_challenge` | دالة |
| `اجينتيد_تشالينج_ريكويست_تشالينج` | `agentid.challenge.request_challenge` | دالة |
| `اجينتيد_دايمون_دايمون_اجينت` | `agentid.daemon.DaemonAgent` | دالة |
| `اجينتيد_دايمون_دايمون_اجينت_إلى_قاموس` | `agentid.daemon.DaemonAgent.to_dict` | دالة |
| `اجينتيد_دايمون_دايمون_اجينت_تروست_هيديرس` | `agentid.daemon.DaemonAgent.trust_headers` | دالة |
| `اجينتيد_دايمون_دايمون_اجينت_حدّث_موديل` | `agentid.daemon.DaemonAgent.update_model` | دالة |
| `اجينتيد_دايمون_دايمون_اجينت_ريبورت_كونتيكست_شيفت` | `agentid.daemon.DaemonAgent.report_context_shift` | دالة |
| `اجينتيد_دايمون_دايمون_اجينت_ريجيستير` | `agentid.daemon.DaemonAgent.register` | دالة |
| `اجينتيد_دايمون_دايمون_اجينت_سيجن_اكتيون` | `agentid.daemon.DaemonAgent.sign_action` | دالة |
| `اجينتيد_دايمون_دايمون_اجينت_فروم_يكسيستينج` | `agentid.daemon.DaemonAgent.from_existing` | دالة |
| `اجينتيد_دايمون_دايمون_اجينت_كريديبيليتي_باكيت` | `agentid.daemon.DaemonAgent.credibility_packet` | دالة |
| `اجينتيد_دايمون_دايمون_اجينت_هيرتبيت` | `agentid.daemon.DaemonAgent.heartbeat` | دالة |
| `اجينتيد_ديد_إنشاء_ديد_ابس` | `agentid.did.create_did_aps` | دالة |
| `اجينتيد_ديد_إنشاء_ديد_اجينتيد` | `agentid.did.create_did_agentid` | دالة |
| `اجينتيد_ديد_إنشاء_يدينتيتي_ويث_ديدس` | `agentid.did.create_identity_with_dids` | دالة |
| `اجينتيد_ديد_امسح_اجينتيد_ريجيستري` | `agentid.did.clear_agentid_registry` | دالة |
| `اجينتيد_ديد_ريجيستير_اجينتيد_مفتاح` | `agentid.did.register_agentid_key` | دالة |
| `اجينتيد_ديد_ريسولف_ديد` | `agentid.did.resolve_did` | دالة |
| `اجينتيد_ديد_ريسولف_ديد_ابس` | `agentid.did.resolve_did_aps` | دالة |
| `اجينتيد_ديد_ريسولف_ديد_اجينتيد` | `agentid.did.resolve_did_agentid` | دالة |
| `اجينتيد_ديد_ريسولف_ديد_مفتاح` | `agentid.did.resolve_did_key` | دالة |
| `اجينتيد_ديد_ريسولف_ديد_ويب` | `agentid.did.resolve_did_web` | دالة |
| `اجينتيد_ديد_سيجن_ويث_ديد` | `agentid.did.sign_with_did` | دالة |
| `اجينتيد_ديد_فيريفي_اجينت_فول` | `agentid.did.verify_agent_full` | دالة |
| `اجينتيد_ديد_فيريفي_ويث_ديد` | `agentid.did.verify_with_did` | دالة |
| `اجينتيد_ديد_فيريفي_ينتيتي` | `agentid.did.verify_entity` | دالة |
| `اجينتيد_ديد_فيريفي_ينفيلوب_ديد` | `agentid.did.verify_envelope_did` | دالة |
| `اجينتيد_سبيندينج_سبيندينج_خطأ` | `agentid.spending.SpendingError` | دالة |
| `اجينتيد_سبيندينج_سبيندينج_كلينت` | `agentid.spending.SpendingClient` | دالة |
| `اجينتيد_سبيندينج_سبيندينج_كلينت_تشيك_سبيندينج_اوثوريتي` | `agentid.spending.SpendingClient.check_spending_authority` | دالة |
| `اجينتيد_سبيندينج_سبيندينج_كلينت_جلب_ديلي_ريمينينج` | `agentid.spending.SpendingClient.get_daily_remaining` | دالة |
| `اجينتيد_سبيندينج_سبيندينج_كلينت_جلب_سبيندينج_هيستوري` | `agentid.spending.SpendingClient.get_spending_history` | دالة |
| `اجينتيد_سبيندينج_سبيندينج_كلينت_ريكورد_سبيند` | `agentid.spending.SpendingClient.record_spend` | دالة |
| `اجينتيد_سبيندينج_سبيندينج_نتيجة` | `agentid.spending.SpendingResult` | دالة |
| `اجينتيد_قنتم_بريدج_إنشاء_سوبسكريب_بارامس` | `agentid.qntm_bridge.create_subscribe_params` | دالة |
| `اجينتيد_قنتم_بريدج_اتاتش_سيرتيفيكات` | `agentid.qntm_bridge.attach_certificate` | دالة |
| `اجينتيد_قنتم_بريدج_جينيرات_قنتم_يدينتيتي` | `agentid.qntm_bridge.generate_qntm_identity` | دالة |
| `اجينتيد_قنتم_بريدج_سيجن_تشالينج` | `agentid.qntm_bridge.sign_challenge` | دالة |
| `اجينتيد_قنتم_بريدج_قنتم_اجينت_يدينتيتي` | `agentid.qntm_bridge.QntmAgentIdentity` | دالة |
| `اجينتيد_كريبتو_إنشاء_سيرتيفيكات` | `agentid.crypto.create_certificate` | دالة |
| `اجينتيد_كريبتو_إنشاء_ونيرشيب_بروف` | `agentid.crypto.create_ownership_proof` | دالة |
| `اجينتيد_كريبتو_اجينت_سيرتيفيكات` | `agentid.crypto.AgentCertificate` | دالة |
| `اجينتيد_كريبتو_اجينت_سيرتيفيكات_إلى_قاموس` | `agentid.crypto.AgentCertificate.to_dict` | دالة |
| `اجينتيد_كريبتو_بارس_سيرتيفيكات` | `agentid.crypto.parse_certificate` | دالة |
| `اجينتيد_كريبتو_بيمينتس_الوليست_ينتري` | `agentid.crypto_payments.AllowlistEntry` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_خطأ` | `agentid.crypto_payments.PaymentError` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_ريكورد` | `agentid.crypto_payments.PaymentRecord` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_سيتينجس` | `agentid.crypto_payments.PaymentSettings` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت` | `agentid.crypto_payments.PaymentClient` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_أضف_إلى_الوليست` | `agentid.crypto_payments.PaymentClient.add_to_allowlist` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_إنشاء_بيمينت_ينتينت` | `agentid.crypto_payments.PaymentClient.create_payment_intent` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_ابروف_بيمينت` | `agentid.crypto_payments.PaymentClient.approve_payment` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_احذف_فروم_الوليست` | `agentid.crypto_payments.PaymentClient.remove_from_allowlist` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_بي_هومان` | `agentid.crypto_payments.PaymentClient.pay_human` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_جلب_الوليست` | `agentid.crypto_payments.PaymentClient.get_allowlist` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_جلب_بيمينت_سيتينجس` | `agentid.crypto_payments.PaymentClient.get_payment_settings` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_جلب_بيمينت_هيستوري` | `agentid.crypto_payments.PaymentClient.get_payment_history` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_جلب_بيندينج_ابروفالس` | `agentid.crypto_payments.PaymentClient.get_pending_approvals` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_ديني_بيمينت` | `agentid.crypto_payments.PaymentClient.deny_payment` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_فريز_اجينت` | `agentid.crypto_payments.PaymentClient.freeze_agent` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_ونفريز_اجينت` | `agentid.crypto_payments.PaymentClient.unfreeze_agent` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_كلينت_يكسيكوت_بيمينت` | `agentid.crypto_payments.PaymentClient.execute_payment` | دالة |
| `اجينتيد_كريبتو_بيمينتس_بيمينت_ينتينت` | `agentid.crypto_payments.PaymentIntent` | دالة |
| `اجينتيد_كريبتو_فيريفي_سيرتيفيكات` | `agentid.crypto.verify_certificate` | دالة |
| `اجينتيد_كريبتو_فيريفي_سيرتيفيكات_سيجناتور_فقط` | `agentid.crypto.verify_certificate_signature_only` | دالة |
| `اجينتيد_كريبتو_فيريفي_ونيرشيب_بروف` | `agentid.crypto.verify_ownership_proof` | دالة |
| `اجينتيد_كلينت_اجينت_نتيجة` | `agentid.client.AgentResult` | دالة |
| `اجينتيد_كلينت_اجينتس` | `agentid.client.Agents` | دالة |
| `اجينتيد_كلينت_اجينتس_اتاتش_كريدينتيال` | `agentid.client.Agents.attach_credential` | دالة |
| `اجينتيد_كلينت_اجينتس_بيند_واليت` | `agentid.client.Agents.bind_wallet` | دالة |
| `اجينتيد_كلينت_اجينتس_بيند_يد_25519` | `agentid.client.Agents.bind_ed25519` | دالة |
| `اجينتيد_كلينت_اجينتس_تروست_هيدير` | `agentid.client.Agents.trust_header` | دالة |
| `اجينتيد_كلينت_اجينتس_جلب_بالانك` | `agentid.client.Agents.get_balance` | دالة |
| `اجينتيد_كلينت_اجينتس_جلب_واليت` | `agentid.client.Agents.get_wallet` | دالة |
| `اجينتيد_كلينت_اجينتس_حدّث_ميتاداتا` | `agentid.client.Agents.update_metadata` | دالة |
| `اجينتيد_كلينت_اجينتس_ديسكوفير` | `agentid.client.Agents.discover` | دالة |
| `اجينتيد_كلينت_اجينتس_ديليجات` | `agentid.client.Agents.delegate` | دالة |
| `اجينتيد_كلينت_اجينتس_ريجيستير` | `agentid.client.Agents.register` | دالة |
| `اجينتيد_كلينت_اجينتس_ريسبوند` | `agentid.client.Agents.respond` | دالة |
| `اجينتيد_كلينت_اجينتس_فيريفي` | `agentid.client.Agents.verify` | دالة |
| `اجينتيد_كلينت_اجينتس_فيريفي_بروف` | `agentid.client.Agents.verify_proof` | دالة |
| `اجينتيد_كلينت_اجينتس_قائمة_ديليجاتيونس` | `agentid.client.Agents.list_delegations` | دالة |
| `اجينتيد_كلينت_اجينتس_قائمة_كريدينتيالس` | `agentid.client.Agents.list_credentials` | دالة |
| `اجينتيد_كلينت_اجينتس_كريديبيليتي_باكيت` | `agentid.client.Agents.credibility_packet` | دالة |
| `اجينتيد_كلينت_اجينتس_كونيكت` | `agentid.client.Agents.connect` | دالة |
| `اجينتيد_كلينت_اجينتس_واليت` | `agentid.client.Agents.wallet` | دالة |
| `اجينتيد_كلينت_اجينتس_ينبوكس` | `agentid.client.Agents.inbox` | دالة |
| `اجينتيد_كلينت_كلينت` | `agentid.client.Client` | دالة |
| `اجينتيد_واليت_بويلد_بيندينج_ميساج` | `agentid.wallet.build_binding_message` | دالة |
| `اجينتيد_واليت_بيند_واليت` | `agentid.wallet.bind_wallet` | دالة |
| `اجينتيد_واليت_جلب_واليت` | `agentid.wallet.get_wallet` | دالة |
| `اجينتيد_يد_25519_فيريفي_ينتيروب_فيكتورس` | `agentid.ed25519.verify_interop_vectors` | دالة |
| `اجينتيد_يد_25519_يد_25519_بوب_إلى_كس_25519` | `agentid.ed25519.ed25519_pub_to_x25519` | دالة |
| `اجينتيد_يد_25519_يد_25519_يدينتيتي` | `agentid.ed25519.Ed25519Identity` | دالة |
| `اجينتيد_يد_25519_يد_25519_يدينتيتي_إلى_قاموس` | `agentid.ed25519.Ed25519Identity.to_dict` | دالة |
| `اجينتيد_يد_25519_يد_25519_يدينتيتي_جينيرات` | `agentid.ed25519.Ed25519Identity.generate` | دالة |
| `اجينتيد_يد_25519_يد_25519_يدينتيتي_سيجن` | `agentid.ed25519.Ed25519Identity.sign` | دالة |
| `اجينتيد_يد_25519_يد_25519_يدينتيتي_فروم_بريفات_بايتات` | `agentid.ed25519.Ed25519Identity.from_private_bytes` | دالة |
| `اجينتيد_يد_25519_يد_25519_يدينتيتي_فروم_سيد` | `agentid.ed25519.Ed25519Identity.from_seed` | دالة |
| `اجينتيد_يد_25519_يد_25519_يدينتيتي_فيريفي` | `agentid.ed25519.Ed25519Identity.verify` | دالة |
| `اجينتيد_اجينت_واليت_BASE_URL` | `agentid.agent_wallet.BASE_URL` | ثابت |
| `اجينتيد_اجينت_واليت_TYPE_تشيكينج` | `agentid.agent_wallet.TYPE_CHECKING` | ثابت |
| `اجينتيد_تروست_ليفيلس_تروست_ليفيل_L1_ريجيستيريد` | `agentid.trust_levels.TrustLevel.L1_REGISTERED` | ثابت |
| `اجينتيد_تروست_ليفيلس_تروست_ليفيل_L2_فيريفيد` | `agentid.trust_levels.TrustLevel.L2_VERIFIED` | ثابت |
| `اجينتيد_تروست_ليفيلس_تروست_ليفيل_L3_سيكوريد` | `agentid.trust_levels.TrustLevel.L3_SECURED` | ثابت |
| `اجينتيد_تروست_ليفيلس_تروست_ليفيل_L4_سيرتيفيد` | `agentid.trust_levels.TrustLevel.L4_CERTIFIED` | ثابت |
| `اجينتيد_تروست_ليفيلس_ليجاسي_L0_MAPS_TO` | `agentid.trust_levels.LEGACY_L0_MAPS_TO` | ثابت |
| `اجينتيد_دايمون_BASE_URL` | `agentid.daemon.BASE_URL` | ثابت |
| `اجينتيد_ديد_CORPO_API_BASE` | `agentid.did.CORPO_API_BASE` | ثابت |
| `اجينتيد_سبيندينج_BASE_URL` | `agentid.spending.BASE_URL` | ثابت |
| `اجينتيد_قنتم_بريدج_BASE_URL` | `agentid.qntm_bridge.BASE_URL` | ثابت |
| `اجينتيد_كريبتو_بيمينتس_BASE_URL` | `agentid.crypto_payments.BASE_URL` | ثابت |
| `اجينتيد_كلينت_BASE_URL` | `agentid.client.BASE_URL` | ثابت |
| `اجينتيد_واليت_BASE_URL` | `agentid.wallet.BASE_URL` | ثابت |
