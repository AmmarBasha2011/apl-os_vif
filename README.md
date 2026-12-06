# مكتبة os_vif للغة APL

مكتبة os_vif للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `os_vif`.

## التثبيت

```
عمار مكتبة تحميل os_vif
```

أو من داخل مشروعك:

```apl
استورد os_vif
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `os_vif`، فلازم تكون متسطبة:

```
pip install os_vif
```

## الكلمات اللي بتضيفها

**131 عنصراً عربياً** (الدوال: 89، الثوابت: 42).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وس_فيف_استثناء_استثناء_أساس` | `os_vif.exception.ExceptionBase` | دالة |
| `وس_فيف_استثناء_استثناء_أساس_فورمات_ميساج` | `os_vif.exception.ExceptionBase.format_message` | دالة |
| `وس_فيف_استثناء_بلوج_استثناء` | `os_vif.exception.PlugException` | دالة |
| `وس_فيف_استثناء_ليبراري_نوت_ينيتياليزيد` | `os_vif.exception.LibraryNotInitialized` | دالة |
| `وس_فيف_استثناء_نو_سوبورتيد_VIF_فيرسيون` | `os_vif.exception.NoSupportedVIFVersion` | دالة |
| `وس_فيف_استثناء_نو_سوبورتيد_بورت_بروفيل_فيرسيون` | `os_vif.exception.NoSupportedPortProfileVersion` | دالة |
| `وس_فيف_استثناء_نو_ماتشينج_VIF_كلاس` | `os_vif.exception.NoMatchingVIFClass` | دالة |
| `وس_فيف_استثناء_نو_ماتشينج_بلوجين` | `os_vif.exception.NoMatchingPlugin` | دالة |
| `وس_فيف_استثناء_نو_ماتشينج_بورت_بروفيل_كلاس` | `os_vif.exception.NoMatchingPortProfileClass` | دالة |
| `وس_فيف_استثناء_نوت_يمبليمينتيد_فور_OS` | `os_vif.exception.NotImplementedForOS` | دالة |
| `وس_فيف_استثناء_نيتورك_ميسينج_فيسيكال_نيتورك` | `os_vif.exception.NetworkMissingPhysicalNetwork` | دالة |
| `وس_فيف_استثناء_نيتورك_ينتيرفاك_نوت_فاوند` | `os_vif.exception.NetworkInterfaceNotFound` | دالة |
| `وس_فيف_استثناء_نيتورك_ينتيرفاك_نوع_نوت_ديفينيد` | `os_vif.exception.NetworkInterfaceTypeNotDefined` | دالة |
| `وس_فيف_استثناء_ونبلوج_استثناء` | `os_vif.exception.UnplugException` | دالة |
| `وس_فيف_استثناء_يكستيرنال_يمبورت` | `os_vif.exception.ExternalImport` | دالة |
| `وس_فيف_بلوج` | `os_vif.plug` | دالة |
| `وس_فيف_بلوجين_بلوجين_أساس` | `os_vif.plugin.PluginBase` | دالة |
| `وس_فيف_بلوجين_بلوجين_أساس_بلوج` | `os_vif.plugin.PluginBase.plug` | دالة |
| `وس_فيف_بلوجين_بلوجين_أساس_حمّل` | `os_vif.plugin.PluginBase.load` | دالة |
| `وس_فيف_بلوجين_بلوجين_أساس_ديسكريب` | `os_vif.plugin.PluginBase.describe` | دالة |
| `وس_فيف_بلوجين_بلوجين_أساس_ونبلوج` | `os_vif.plugin.PluginBase.unplug` | دالة |
| `وس_فيف_تعريب_ترانسلات` | `os_vif.i18n.translate` | دالة |
| `وس_فيف_تعريب_جلب_افيلابل_لانجواجيس` | `os_vif.i18n.get_available_languages` | دالة |
| `وس_فيف_هوست_معلومات` | `os_vif.host_info` | دالة |
| `وس_فيف_وبتس_قائمة_بلوجينس_وبتس` | `os_vif.opts.list_plugins_opts` | دالة |
| `وس_فيف_وبجيكتس_أساس_فيرسيونيد_وبجيكت` | `os_vif.objects.base.VersionedObject` | دالة |
| `وس_فيف_وبجيكتس_أساس_فيرسيونيد_وبجيكت_برينتابل_ميكسين` | `os_vif.objects.base.VersionedObjectPrintableMixin` | دالة |
| `وس_فيف_وبجيكتس_ثابت_يب_ثابت_IP` | `os_vif.objects.fixed_ip.FixedIP` | دالة |
| `وس_فيف_وبجيكتس_ثابت_يب_ثابت_IP_قائمة` | `os_vif.objects.fixed_ip.FixedIPList` | دالة |
| `وس_فيف_وبجيكتس_راوت_راوت` | `os_vif.objects.route.Route` | دالة |
| `وس_فيف_وبجيكتس_راوت_راوت_قائمة` | `os_vif.objects.route.RouteList` | دالة |
| `وس_فيف_وبجيكتس_ريجيستير_كل` | `os_vif.objects.register_all` | دالة |
| `وس_فيف_وبجيكتس_سوبنيت_سوبنيت` | `os_vif.objects.subnet.Subnet` | دالة |
| `وس_فيف_وبجيكتس_سوبنيت_سوبنيت_قائمة` | `os_vif.objects.subnet.SubnetList` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIFV_هوست_وسير` | `os_vif.objects.vif.VIFVHostUser` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIFV_هوست_وسير_وبج_ماك_كومباتيبل` | `os_vif.objects.vif.VIFVHostUser.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_أساس` | `os_vif.objects.vif.VIFBase` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_افتح_V_سويتش` | `os_vif.objects.vif.VIFOpenVSwitch` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بريدج` | `os_vif.objects.vif.VIFBridge` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبج` | `os_vif.objects.vif.VIFPortProfile8021Qbg` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبج_وبج_ماك_كومباتيبل` | `os_vif.objects.vif.VIFPortProfile8021Qbg.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبه` | `os_vif.objects.vif.VIFPortProfile8021Qbh` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبه_وبج_ماك_كومباتيبل` | `os_vif.objects.vif.VIFPortProfile8021Qbh.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_افتح_V_سويتش` | `os_vif.objects.vif.VIFPortProfileFPOpenVSwitch` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_افتح_V_سويتش_وبج_ماك_كومباتيبل` | `os_vif.objects.vif.VIFPortProfileFPOpenVSwitch.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_بريدج` | `os_vif.objects.vif.VIFPortProfileFPBridge` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_بريدج_وبج_ماك_كومباتيبل` | `os_vif.objects.vif.VIFPortProfileFPBridge.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_تاب` | `os_vif.objects.vif.VIFPortProfileFPTap` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_تاب_وبج_ماك_كومباتيبل` | `os_vif.objects.vif.VIFPortProfileFPTap.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_K_8_س_DPDK` | `os_vif.objects.vif.VIFPortProfileK8sDPDK` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_K_8_س_DPDK_وبج_ماك_كومباتيبل` | `os_vif.objects.vif.VIFPortProfileK8sDPDK.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_OVS_ريبريسينتور` | `os_vif.objects.vif.VIFPortProfileOVSRepresentor` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_OVS_ريبريسينتور_وبج_ماك_كومباتيبل` | `os_vif.objects.vif.VIFPortProfileOVSRepresentor.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_أساس` | `os_vif.objects.vif.VIFPortProfileBase` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_افتح_V_سويتش` | `os_vif.objects.vif.VIFPortProfileOpenVSwitch` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_افتح_V_سويتش_وبج_ماك_كومباتيبل` | `os_vif.objects.vif.VIFPortProfileOpenVSwitch.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_جينيريك` | `os_vif.objects.vif.VIFGeneric` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_ديريكت` | `os_vif.objects.vif.VIFDirect` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_نيستيد_DPDK` | `os_vif.objects.vif.VIFNestedDPDK` | دالة |
| `وس_فيف_وبجيكتس_فيف_VIF_هوست_ديفيك` | `os_vif.objects.vif.VIFHostDevice` | دالة |
| `وس_فيف_وبجيكتس_فيف_داتاباث_وفلود_أساس` | `os_vif.objects.vif.DatapathOffloadBase` | دالة |
| `وس_فيف_وبجيكتس_فيف_داتاباث_وفلود_ريبريسينتور` | `os_vif.objects.vif.DatapathOffloadRepresentor` | دالة |
| `وس_فيف_وبجيكتس_فيلدس_VIFV_هوست_وسير_نمط` | `os_vif.objects.fields.VIFVHostUserMode` | دالة |
| `وس_فيف_وبجيكتس_فيلدس_VIFV_هوست_وسير_نمط_فيلد` | `os_vif.objects.fields.VIFVHostUserModeField` | دالة |
| `وس_فيف_وبجيكتس_فيلدس_VIF_ديريكت_نمط` | `os_vif.objects.fields.VIFDirectMode` | دالة |
| `وس_فيف_وبجيكتس_فيلدس_VIF_ديريكت_نمط_فيلد` | `os_vif.objects.fields.VIFDirectModeField` | دالة |
| `وس_فيف_وبجيكتس_فيلدس_VIF_هوست_ديفيك_ديف_نوع` | `os_vif.objects.fields.VIFHostDeviceDevType` | دالة |
| `وس_فيف_وبجيكتس_فيلدس_VIF_هوست_ديفيك_ديف_نوع_فيلد` | `os_vif.objects.fields.VIFHostDeviceDevTypeField` | دالة |
| `وس_فيف_وبجيكتس_فيلدس_قائمة_من_IP_ادريس_فيلد` | `os_vif.objects.fields.ListOfIPAddressField` | دالة |
| `وس_فيف_وبجيكتس_نيتورك_نيتورك` | `os_vif.objects.network.Network` | دالة |
| `وس_فيف_وبجيكتس_نيتورك_نيتورك_وبج_ماك_كومباتيبل` | `os_vif.objects.network.Network.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_VIF_معلومات` | `os_vif.objects.host_info.HostVIFInfo` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_VIF_معلومات_جلب_كومون_فيرسيون` | `os_vif.objects.host_info.HostVIFInfo.get_common_version` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_VIF_معلومات_وبج_ماك_كومباتيبل` | `os_vif.objects.host_info.HostVIFInfo.obj_make_compatible` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_بلوجين_معلومات` | `os_vif.objects.host_info.HostPluginInfo` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_بلوجين_معلومات_جلب_فيف` | `os_vif.objects.host_info.HostPluginInfo.get_vif` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_بلوجين_معلومات_صفّي_فيف_أنواع` | `os_vif.objects.host_info.HostPluginInfo.filter_vif_types` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_بلوجين_معلومات_يملك_فيف` | `os_vif.objects.host_info.HostPluginInfo.has_vif` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_بورت_بروفيل_معلومات` | `os_vif.objects.host_info.HostPortProfileInfo` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_بورت_بروفيل_معلومات_جلب_كومون_فيرسيون` | `os_vif.objects.host_info.HostPortProfileInfo.get_common_version` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_معلومات` | `os_vif.objects.host_info.HostInfo` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_معلومات_جلب_بلوجين` | `os_vif.objects.host_info.HostInfo.get_plugin` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_معلومات_صفّي_فيف_أنواع` | `os_vif.objects.host_info.HostInfo.filter_vif_types` | دالة |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_معلومات_يملك_بلوجين` | `os_vif.objects.host_info.HostInfo.has_plugin` | دالة |
| `وس_فيف_وبجيكتس_ينستانك_معلومات_ينستانك_معلومات` | `os_vif.objects.instance_info.InstanceInfo` | دالة |
| `وس_فيف_وتيلس_ضبط_ماسك` | `os_vif.utils.set_mask` | دالة |
| `وس_فيف_وتيلس_ونسيت_ماسك` | `os_vif.utils.unset_mask` | دالة |
| `وس_فيف_ونبلوج` | `os_vif.unplug` | دالة |
| `وس_فيف_ينيتياليز` | `os_vif.initialize` | دالة |
| `وس_فيف_بلوجين_TYPE_تشيكينج` | `os_vif.plugin.TYPE_CHECKING` | ثابت |
| `وس_فيف_تعريب_دومين` | `os_vif.i18n.DOMAIN` | ثابت |
| `وس_فيف_وبتس_TYPE_تشيكينج` | `os_vif.opts.TYPE_CHECKING` | ثابت |
| `وس_فيف_وبجيكتس_TYPE_تشيكينج` | `os_vif.objects.TYPE_CHECKING` | ثابت |
| `وس_فيف_وبجيكتس_أساس_فيرسيونيد_وبجيكت_OBJ_بروجيكت_ناميسباك` | `os_vif.objects.base.VersionedObject.OBJ_PROJECT_NAMESPACE` | ثابت |
| `وس_فيف_وبجيكتس_ثابت_يب_ثابت_IP_فيرسيون` | `os_vif.objects.fixed_ip.FixedIP.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_ثابت_يب_ثابت_IP_قائمة_فيرسيون` | `os_vif.objects.fixed_ip.FixedIPList.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_راوت_راوت_فيرسيون` | `os_vif.objects.route.Route.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_راوت_راوت_قائمة_فيرسيون` | `os_vif.objects.route.RouteList.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_سوبنيت_سوبنيت_فيرسيون` | `os_vif.objects.subnet.Subnet.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_سوبنيت_سوبنيت_قائمة_فيرسيون` | `os_vif.objects.subnet.SubnetList.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIFV_هوست_وسير_فيرسيون` | `os_vif.objects.vif.VIFVHostUser.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_أساس_فيرسيون` | `os_vif.objects.vif.VIFBase.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_افتح_V_سويتش_فيرسيون` | `os_vif.objects.vif.VIFOpenVSwitch.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_بريدج_فيرسيون` | `os_vif.objects.vif.VIFBridge.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبج_فيرسيون` | `os_vif.objects.vif.VIFPortProfile8021Qbg.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_8021_قبه_فيرسيون` | `os_vif.objects.vif.VIFPortProfile8021Qbh.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_افتح_V_سويتش_فيرسيون` | `os_vif.objects.vif.VIFPortProfileFPOpenVSwitch.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_بريدج_فيرسيون` | `os_vif.objects.vif.VIFPortProfileFPBridge.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_FP_تاب_فيرسيون` | `os_vif.objects.vif.VIFPortProfileFPTap.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_K_8_س_DPDK_فيرسيون` | `os_vif.objects.vif.VIFPortProfileK8sDPDK.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_OVS_ريبريسينتور_فيرسيون` | `os_vif.objects.vif.VIFPortProfileOVSRepresentor.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_أساس_فيرسيون` | `os_vif.objects.vif.VIFPortProfileBase.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_بورت_بروفيل_افتح_V_سويتش_فيرسيون` | `os_vif.objects.vif.VIFPortProfileOpenVSwitch.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_جينيريك_فيرسيون` | `os_vif.objects.vif.VIFGeneric.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_ديريكت_فيرسيون` | `os_vif.objects.vif.VIFDirect.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_نيستيد_DPDK_فيرسيون` | `os_vif.objects.vif.VIFNestedDPDK.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_VIF_هوست_ديفيك_فيرسيون` | `os_vif.objects.vif.VIFHostDevice.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_داتاباث_وفلود_أساس_فيرسيون` | `os_vif.objects.vif.DatapathOffloadBase.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيف_داتاباث_وفلود_ريبريسينتور_فيرسيون` | `os_vif.objects.vif.DatapathOffloadRepresentor.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_فيلدس_VIFV_هوست_وسير_نمط_سيرفير` | `os_vif.objects.fields.VIFVHostUserMode.SERVER` | ثابت |
| `وس_فيف_وبجيكتس_فيلدس_VIFV_هوست_وسير_نمط_كلينت` | `os_vif.objects.fields.VIFVHostUserMode.CLIENT` | ثابت |
| `وس_فيف_وبجيكتس_فيلدس_VIF_ديريكت_نمط_VEPA` | `os_vif.objects.fields.VIFDirectMode.VEPA` | ثابت |
| `وس_فيف_وبجيكتس_فيلدس_VIF_ديريكت_نمط_باسثراوغ` | `os_vif.objects.fields.VIFDirectMode.PASSTHROUGH` | ثابت |
| `وس_فيف_وبجيكتس_فيلدس_VIF_ديريكت_نمط_بريدج` | `os_vif.objects.fields.VIFDirectMode.BRIDGE` | ثابت |
| `وس_فيف_وبجيكتس_فيلدس_VIF_هوست_ديفيك_ديف_نوع_جينيريك` | `os_vif.objects.fields.VIFHostDeviceDevType.GENERIC` | ثابت |
| `وس_فيف_وبجيكتس_فيلدس_VIF_هوست_ديفيك_ديف_نوع_يثيرنيت` | `os_vif.objects.fields.VIFHostDeviceDevType.ETHERNET` | ثابت |
| `وس_فيف_وبجيكتس_نيتورك_نيتورك_فيرسيون` | `os_vif.objects.network.Network.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_VIF_معلومات_فيرسيون` | `os_vif.objects.host_info.HostVIFInfo.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_بلوجين_معلومات_فيرسيون` | `os_vif.objects.host_info.HostPluginInfo.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_هوست_معلومات_هوست_بورت_بروفيل_معلومات_فيرسيون` | `os_vif.objects.host_info.HostPortProfileInfo.VERSION` | ثابت |
| `وس_فيف_وبجيكتس_ينستانك_معلومات_ينستانك_معلومات_فيرسيون` | `os_vif.objects.instance_info.InstanceInfo.VERSION` | ثابت |
