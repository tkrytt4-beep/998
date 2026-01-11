# موقع التتبع الجغرافي

موقع لتتبع الموقع الجغرافي للمستخدمين.

## المميزات

- توليد روابط تتبع فريدة
- تتبع الموقع الجغرافي بدقة
- عرض الموقع على خريطة تفاعلية
- جمع معلومات شاملة عن المستخدم (المتصفح، نظام التشغيل، الجهاز)
- واجهة مستخدم حديثة ومتطورة

## متطلبات التشغيل

- Python 3.11+
- Flask
- requests
- user-agents

## التشغيل المحلي

```bash
pip install -r requirements.txt
python app.py
```

الموقع سيكون متاحاً على: http://localhost:5000

## النشر على Railway

1. سجّل دخول إلى [Railway](https://railway.com)
2. أنشئ مشروع جديد
3. اربط مع Git repository أو ارفع الملفات
4. Railway سيتعرف تلقائياً على Python و requirements.txt
5. الموقع سيكون متاحاً على رابط Railway

## الملفات المهمة

- `app.py` - التطبيق الرئيسي
- `requirements.txt` - المتطلبات
- `Procfile` - إعدادات التشغيل على Railway
- `runtime.txt` - إصدار Python
- `templates/` - ملفات HTML
- `static/` - ملفات CSS و JavaScript
- `data/` - مجلد حفظ البيانات (يُنشأ تلقائياً)
