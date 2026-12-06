"""مولّد تلقائياً — مكتبة os_vif لـ APL.

مكتبة os_vif للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية os_vif، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OS_VIF_FUNCS = {
    "وس_فيف_استثناء_استثناء_أساس": "os_vif.exception.ExceptionBase",
    "وس_فيف_استثناء_استثناء_أساس_فورمات_ميساج": "os_vif.exception.ExceptionBase.format_message",
    "وس_فيف_استثناء_بلوج_استثناء": "os_vif.exception.PlugException",
    "وس_فيف_استثناء_ليبراري_نوت_ينيتياليزيد": "os_vif.exception.LibraryNotInitialized",
    "وس_فيف_استثناء_نو_سوبورتيد_VIF_فيرسيون": "os_vif.exception.NoSupportedVIFVersion",
    "وس_فيف_استثناء_نو_سوبورتيد_بورت_بروفيل_فيرسيون": "os_vif.exception.NoSupportedPortProfileVersion",
    "وس_فيف_استثناء_نو_ماتشينج_VIF_كلاس": "os_vif.exception.NoMatchingVIFClass",
    "وس_فيف_استثناء_نو_ماتشينج_بلوجين": "os_vif.exception.NoMatchingPlugin",
    "وس_فيف_استثناء_نو_ماتشينج_بورت_بروفيل_كلاس": "os_vif.exception.NoMatchingPortProfileClass",
    "وس_فيف_استثناء_نوت_يمبليمينتيد_فور_OS": "os_vif.exception.NotImplementedForOS",
    "وس_فيف_استثناء_نيتورك_ميسينج_فيسيكال_نيتورك": "os_vif.exception.NetworkMissingPhysicalNetwork",
    "وس_فيف_استثناء_نيتورك_ينتيرفاك_نوت_فاوند": "os_vif.exception.NetworkInterfaceNotFound",
    "وس_فيف_استثناء_نيتورك_ينتيرفاك_نوع_نوت_ديفينيد": "os_vif.exception.NetworkInterfaceTypeNotDefined",
    "وس_فيف_استثناء_ونبلوج_استثناء": "os_vif.exception.UnplugException",
    "وس_فيف_استثناء_يكستيرنال_يمبورت": "os_vif.exception.ExternalImport",
    "وس_فيف_بلوج": "os_vif.plug",
    "وس_فيف_بلوجين_بلوجين_أساس": "os_vif.plugin.PluginBase",
    "وس_فيف_بلوجين_بلوجين_أساس_بلوج": "os_vif.plugin.PluginBase.plug",
    "وس_فيف_بلوجين_بلوجين_أساس_حمّل": "os_vif.plugin.PluginBase.load",
    "وس_فيف_بلوجين_بلوجين_أساس_ديسكريب": "os_vif.plugin.PluginBase.describe",
    "وس_فيف_بلوجين_بلوجين_أساس_ونبلوج": "os_vif.plugin.PluginBase.unplug",
    "وس_فيف_تعريب_ترانسلات": "os_vif.i18n.translate",
    "وس_فيف_تعريب_جلب_افيلابل_لانجواجيس": "os_vif.i18n.get_available_languages",
    "وس_فيف_هوست_معلومات": "os_vif.host_info",
    "وس_فيف_وبتس_قائمة_بلوجينس_وبتس": "os_vif.opts.list_plugins_opts",
    "وس_فيف_وبجيكتس_أساس_فيرسيونيد_وبجيكت": "os_vif.objects.base.VersionedObject",
    "وس_فيف_وبجيكتس_أساس_فيرسيونيد_وبجيكت_برينتابل_ميكسين": "os_vif.objects.base.VersionedObjectPrintableMixin",
    "وس_فيف_وبجيكتس_ثابت_يب_ثابت_IP": "os_vif.objects.fixed_ip.FixedIP",
    "وس_فيف_وبجيكتس_ثابت_يب_ثابت_IP_قائمة": "os_vif.objects.fixed_ip.FixedIPList",
    "وس_فيف_وبجيكتس_راوت_راوت": "os_vif.objects.route.Route",
    "وس_فيف_وبجيكتس_راوت_راوت_قائمة": "os_vif.objects.route.RouteList",
    "وس_فيف_وبجيكتس_ريجيستير_كل": "os_vif.objects.register_all",
    "وس_فيف_وبجيكتس_سوبنيت_سوبنيت": "os_vif.objects.subnet.Subnet",
    "وس_فيف_وبجيكتس_سوبنيت_سوبنيت_قائمة": "os_vif.objects.subnet.SubnetList",
    "وس_فيف_وبجيكتس_فيف_VIFV_هوست_وسير": "os_vif.objects.vif.VIFVHostUser",
    "وس_فيف_وبجيكتس_فيف_VIFV_هوست_وسير_وبج_ماك_كومباتيبل": "os_vif.objects.vif.VIFVHostUser.obj_make_compatible",
    "وس_فيف_وبجيكتس_فيف_VIF_أساس": "os_vif.objects.vif.VIFBase",
    "وس_فيف_وبجيكتس_فيف_VIF_افتح_V_سويتش": "os_vif.objects.vif.VIFOpenVSwitch",
    "وس_فيف_وبجيكتس_فيف_VIF_بريدج": "os_vif.objects.vif.VIFBridge",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبج": "os_vif.objects.vif.VIFPortProfile8021Qbg",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبج_وبج_ماك_كومباتيبل": "os_vif.objects.vif.VIFPortProfile8021Qbg.obj_make_compatible",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبه": "os_vif.objects.vif.VIFPortProfile8021Qbh",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبه_وبج_ماك_كومباتيبل": "os_vif.objects.vif.VIFPortProfile8021Qbh.obj_make_compatible",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_افتح_V_سويتش": "os_vif.objects.vif.VIFPortProfileFPOpenVSwitch",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_افتح_V_سويتش_وبج_ماك_كومباتيبل": "os_vif.objects.vif.VIFPortProfileFPOpenVSwitch.obj_make_compatible",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_بريدج": "os_vif.objects.vif.VIFPortProfileFPBridge",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_بريدج_وبج_ماك_كومباتيبل": "os_vif.objects.vif.VIFPortProfileFPBridge.obj_make_compatible",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_تاب": "os_vif.objects.vif.VIFPortProfileFPTap",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_تاب_وبج_ماك_كومباتيبل": "os_vif.objects.vif.VIFPortProfileFPTap.obj_make_compatible",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_K_8_س_DPDK": "os_vif.objects.vif.VIFPortProfileK8sDPDK",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_K_8_س_DPDK_وبج_ماك_كومباتيبل": "os_vif.objects.vif.VIFPortProfileK8sDPDK.obj_make_compatible",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_OVS_ريبريسينتور": "os_vif.objects.vif.VIFPortProfileOVSRepresentor",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_OVS_ريبريسينتور_وبج_ماك_كومباتيبل": "os_vif.objects.vif.VIFPortProfileOVSRepresentor.obj_make_compatible",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_أساس": "os_vif.objects.vif.VIFPortProfileBase",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_افتح_V_سويتش": "os_vif.objects.vif.VIFPortProfileOpenVSwitch",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_افتح_V_سويتش_وبج_ماك_كومباتيبل": "os_vif.objects.vif.VIFPortProfileOpenVSwitch.obj_make_compatible",
    "وس_فيف_وبجيكتس_فيف_VIF_جينيريك": "os_vif.objects.vif.VIFGeneric",
    "وس_فيف_وبجيكتس_فيف_VIF_ديريكت": "os_vif.objects.vif.VIFDirect",
    "وس_فيف_وبجيكتس_فيف_VIF_نيستيد_DPDK": "os_vif.objects.vif.VIFNestedDPDK",
    "وس_فيف_وبجيكتس_فيف_VIF_هوست_ديفيك": "os_vif.objects.vif.VIFHostDevice",
    "وس_فيف_وبجيكتس_فيف_داتاباث_وفلود_أساس": "os_vif.objects.vif.DatapathOffloadBase",
    "وس_فيف_وبجيكتس_فيف_داتاباث_وفلود_ريبريسينتور": "os_vif.objects.vif.DatapathOffloadRepresentor",
    "وس_فيف_وبجيكتس_فيلدس_VIFV_هوست_وسير_نمط": "os_vif.objects.fields.VIFVHostUserMode",
    "وس_فيف_وبجيكتس_فيلدس_VIFV_هوست_وسير_نمط_فيلد": "os_vif.objects.fields.VIFVHostUserModeField",
    "وس_فيف_وبجيكتس_فيلدس_VIF_ديريكت_نمط": "os_vif.objects.fields.VIFDirectMode",
    "وس_فيف_وبجيكتس_فيلدس_VIF_ديريكت_نمط_فيلد": "os_vif.objects.fields.VIFDirectModeField",
    "وس_فيف_وبجيكتس_فيلدس_VIF_هوست_ديفيك_ديف_نوع": "os_vif.objects.fields.VIFHostDeviceDevType",
    "وس_فيف_وبجيكتس_فيلدس_VIF_هوست_ديفيك_ديف_نوع_فيلد": "os_vif.objects.fields.VIFHostDeviceDevTypeField",
    "وس_فيف_وبجيكتس_فيلدس_قائمة_من_IP_ادريس_فيلد": "os_vif.objects.fields.ListOfIPAddressField",
    "وس_فيف_وبجيكتس_نيتورك_نيتورك": "os_vif.objects.network.Network",
    "وس_فيف_وبجيكتس_نيتورك_نيتورك_وبج_ماك_كومباتيبل": "os_vif.objects.network.Network.obj_make_compatible",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_VIF_معلومات": "os_vif.objects.host_info.HostVIFInfo",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_VIF_معلومات_جلب_كومون_فيرسيون": "os_vif.objects.host_info.HostVIFInfo.get_common_version",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_VIF_معلومات_وبج_ماك_كومباتيبل": "os_vif.objects.host_info.HostVIFInfo.obj_make_compatible",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_بلوجين_معلومات": "os_vif.objects.host_info.HostPluginInfo",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_بلوجين_معلومات_جلب_فيف": "os_vif.objects.host_info.HostPluginInfo.get_vif",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_بلوجين_معلومات_صفّي_فيف_أنواع": "os_vif.objects.host_info.HostPluginInfo.filter_vif_types",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_بلوجين_معلومات_يملك_فيف": "os_vif.objects.host_info.HostPluginInfo.has_vif",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_بورت_بروفيل_معلومات": "os_vif.objects.host_info.HostPortProfileInfo",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_بورت_بروفيل_معلومات_جلب_كومون_فيرسيون": "os_vif.objects.host_info.HostPortProfileInfo.get_common_version",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_معلومات": "os_vif.objects.host_info.HostInfo",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_معلومات_جلب_بلوجين": "os_vif.objects.host_info.HostInfo.get_plugin",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_معلومات_صفّي_فيف_أنواع": "os_vif.objects.host_info.HostInfo.filter_vif_types",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_معلومات_يملك_بلوجين": "os_vif.objects.host_info.HostInfo.has_plugin",
    "وس_فيف_وبجيكتس_ينستانك_معلومات_ينستانك_معلومات": "os_vif.objects.instance_info.InstanceInfo",
    "وس_فيف_وتيلس_ضبط_ماسك": "os_vif.utils.set_mask",
    "وس_فيف_وتيلس_ونسيت_ماسك": "os_vif.utils.unset_mask",
    "وس_فيف_ونبلوج": "os_vif.unplug",
    "وس_فيف_ينيتياليز": "os_vif.initialize",
}

OS_VIF_CONSTS = {
    "وس_فيف_بلوجين_TYPE_تشيكينج": "os_vif.plugin.TYPE_CHECKING",
    "وس_فيف_تعريب_دومين": "os_vif.i18n.DOMAIN",
    "وس_فيف_وبتس_TYPE_تشيكينج": "os_vif.opts.TYPE_CHECKING",
    "وس_فيف_وبجيكتس_TYPE_تشيكينج": "os_vif.objects.TYPE_CHECKING",
    "وس_فيف_وبجيكتس_أساس_فيرسيونيد_وبجيكت_OBJ_بروجيكت_ناميسباك": "os_vif.objects.base.VersionedObject.OBJ_PROJECT_NAMESPACE",
    "وس_فيف_وبجيكتس_ثابت_يب_ثابت_IP_فيرسيون": "os_vif.objects.fixed_ip.FixedIP.VERSION",
    "وس_فيف_وبجيكتس_ثابت_يب_ثابت_IP_قائمة_فيرسيون": "os_vif.objects.fixed_ip.FixedIPList.VERSION",
    "وس_فيف_وبجيكتس_راوت_راوت_فيرسيون": "os_vif.objects.route.Route.VERSION",
    "وس_فيف_وبجيكتس_راوت_راوت_قائمة_فيرسيون": "os_vif.objects.route.RouteList.VERSION",
    "وس_فيف_وبجيكتس_سوبنيت_سوبنيت_فيرسيون": "os_vif.objects.subnet.Subnet.VERSION",
    "وس_فيف_وبجيكتس_سوبنيت_سوبنيت_قائمة_فيرسيون": "os_vif.objects.subnet.SubnetList.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIFV_هوست_وسير_فيرسيون": "os_vif.objects.vif.VIFVHostUser.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_أساس_فيرسيون": "os_vif.objects.vif.VIFBase.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_افتح_V_سويتش_فيرسيون": "os_vif.objects.vif.VIFOpenVSwitch.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_بريدج_فيرسيون": "os_vif.objects.vif.VIFBridge.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبج_فيرسيون": "os_vif.objects.vif.VIFPortProfile8021Qbg.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبه_فيرسيون": "os_vif.objects.vif.VIFPortProfile8021Qbh.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_افتح_V_سويتش_فيرسيون": "os_vif.objects.vif.VIFPortProfileFPOpenVSwitch.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_بريدج_فيرسيون": "os_vif.objects.vif.VIFPortProfileFPBridge.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_تاب_فيرسيون": "os_vif.objects.vif.VIFPortProfileFPTap.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_K_8_س_DPDK_فيرسيون": "os_vif.objects.vif.VIFPortProfileK8sDPDK.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_OVS_ريبريسينتور_فيرسيون": "os_vif.objects.vif.VIFPortProfileOVSRepresentor.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_أساس_فيرسيون": "os_vif.objects.vif.VIFPortProfileBase.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_افتح_V_سويتش_فيرسيون": "os_vif.objects.vif.VIFPortProfileOpenVSwitch.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_جينيريك_فيرسيون": "os_vif.objects.vif.VIFGeneric.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_ديريكت_فيرسيون": "os_vif.objects.vif.VIFDirect.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_نيستيد_DPDK_فيرسيون": "os_vif.objects.vif.VIFNestedDPDK.VERSION",
    "وس_فيف_وبجيكتس_فيف_VIF_هوست_ديفيك_فيرسيون": "os_vif.objects.vif.VIFHostDevice.VERSION",
    "وس_فيف_وبجيكتس_فيف_داتاباث_وفلود_أساس_فيرسيون": "os_vif.objects.vif.DatapathOffloadBase.VERSION",
    "وس_فيف_وبجيكتس_فيف_داتاباث_وفلود_ريبريسينتور_فيرسيون": "os_vif.objects.vif.DatapathOffloadRepresentor.VERSION",
    "وس_فيف_وبجيكتس_فيلدس_VIFV_هوست_وسير_نمط_سيرفير": "os_vif.objects.fields.VIFVHostUserMode.SERVER",
    "وس_فيف_وبجيكتس_فيلدس_VIFV_هوست_وسير_نمط_كلينت": "os_vif.objects.fields.VIFVHostUserMode.CLIENT",
    "وس_فيف_وبجيكتس_فيلدس_VIF_ديريكت_نمط_VEPA": "os_vif.objects.fields.VIFDirectMode.VEPA",
    "وس_فيف_وبجيكتس_فيلدس_VIF_ديريكت_نمط_باسثراوغ": "os_vif.objects.fields.VIFDirectMode.PASSTHROUGH",
    "وس_فيف_وبجيكتس_فيلدس_VIF_ديريكت_نمط_بريدج": "os_vif.objects.fields.VIFDirectMode.BRIDGE",
    "وس_فيف_وبجيكتس_فيلدس_VIF_هوست_ديفيك_ديف_نوع_جينيريك": "os_vif.objects.fields.VIFHostDeviceDevType.GENERIC",
    "وس_فيف_وبجيكتس_فيلدس_VIF_هوست_ديفيك_ديف_نوع_يثيرنيت": "os_vif.objects.fields.VIFHostDeviceDevType.ETHERNET",
    "وس_فيف_وبجيكتس_نيتورك_نيتورك_فيرسيون": "os_vif.objects.network.Network.VERSION",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_VIF_معلومات_فيرسيون": "os_vif.objects.host_info.HostVIFInfo.VERSION",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_بلوجين_معلومات_فيرسيون": "os_vif.objects.host_info.HostPluginInfo.VERSION",
    "وس_فيف_وبجيكتس_هوست_معلومات_هوست_بورت_بروفيل_معلومات_فيرسيون": "os_vif.objects.host_info.HostPortProfileInfo.VERSION",
    "وس_فيف_وبجيكتس_ينستانك_معلومات_ينستانك_معلومات_فيرسيون": "os_vif.objects.instance_info.InstanceInfo.VERSION",
}

IMPORT_MODULES = ['os_vif', 'os_vif.exception', 'os_vif.i18n', 'os_vif.objects', 'os_vif.objects.base', 'os_vif.objects.fields', 'os_vif.objects.fixed_ip', 'os_vif.objects.host_info', 'os_vif.objects.instance_info', 'os_vif.objects.network', 'os_vif.objects.route', 'os_vif.objects.subnet', 'os_vif.objects.vif', 'os_vif.opts', 'os_vif.plugin', 'os_vif.utils']
IMPORT_CHECK = r"(?<![\w.])(?:os_vif)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OS_VIF_HELP = [
    "# os_vif - مكتبة os_vif للغة APL",
]

_OS_VIF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _os_vif_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OS_VIF_CONSTS:
        return OS_VIF_CONSTS[word]
    if word in OS_VIF_FUNCS:
        return OS_VIF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OS_VIF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OS_VIF_TOKEN.sub(_os_vif_replace, text)
