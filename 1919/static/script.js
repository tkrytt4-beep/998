document.addEventListener('DOMContentLoaded', function() {
    const generateBtn = document.getElementById('generateBtn');
    const resultBox = document.getElementById('result');
    const generatedLink = document.getElementById('generatedLink');
    const copyBtn = document.getElementById('copyBtn');
    const resultsLink = document.getElementById('resultsLink');
    const newLinkBtn = document.getElementById('newLinkBtn');
    const btnText = generateBtn.querySelector('.btn-text');
    const btnLoader = generateBtn.querySelector('.btn-loader');

    generateBtn.addEventListener('click', function() {
        // عرض حالة التحميل
        btnText.style.display = 'none';
        btnLoader.style.display = 'inline';
        generateBtn.disabled = true;

        // إرسال طلب لإنشاء رابط
        fetch('/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                // عرض النتيجة
                generatedLink.value = data.link;
                resultsLink.href = `/results/${data.id}`;
                resultBox.style.display = 'block';
                
                // إخفاء زر الإنشاء
                generateBtn.style.display = 'none';
            } else {
                alert('حدث خطأ أثناء إنشاء الرابط');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('حدث خطأ أثناء إنشاء الرابط');
        })
        .finally(() => {
            // إعادة تعيين حالة الزر
            btnText.style.display = 'inline';
            btnLoader.style.display = 'none';
            generateBtn.disabled = false;
        });
    });

    copyBtn.addEventListener('click', function() {
        generatedLink.select();
        document.execCommand('copy');
        
        // تغيير نص الزر مؤقتاً
        const originalText = copyBtn.textContent;
        copyBtn.textContent = 'تم النسخ!';
        copyBtn.style.background = '#2196F3';
        
        setTimeout(() => {
            copyBtn.textContent = originalText;
            copyBtn.style.background = '#4CAF50';
        }, 2000);
    });

    newLinkBtn.addEventListener('click', function() {
        resultBox.style.display = 'none';
        generateBtn.style.display = 'inline-block';
        generatedLink.value = '';
    });

    // استخدام Clipboard API إذا كان متاحاً
    if (navigator.clipboard) {
        copyBtn.addEventListener('click', function(e) {
            e.preventDefault();
            navigator.clipboard.writeText(generatedLink.value).then(function() {
                const originalText = copyBtn.textContent;
                copyBtn.textContent = 'تم النسخ!';
                copyBtn.style.background = '#2196F3';
                
                setTimeout(() => {
                    copyBtn.textContent = originalText;
                    copyBtn.style.background = '#4CAF50';
                }, 2000);
            });
        });
    }
});
