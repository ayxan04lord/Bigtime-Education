(function() {
    'use strict';
    
    function initFlagPreview() {
        const flagSelect = document.querySelector('select[name="flag_emoji"]');
        
        if (!flagSelect) return;
        
        const preview = document.createElement('img');
        preview.className = 'flag-preview-img';
        preview.id = 'flag-preview';
        preview.style.cssText = `
            display: inline-block;
            width: 120px;
            height: 90px;
            margin-left: 20px;
            vertical-align: middle;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
            object-fit: cover;
            transition: all 0.3s ease;
        `;
        
        const container = flagSelect.parentElement;
        if (container) {
            container.style.display = 'flex';
            container.style.alignItems = 'center';
            container.style.gap = '20px';
            container.appendChild(preview);
        }
        
        function updateFlag(code) {
            if (code) {
                preview.src = `https://flagcdn.com/w320/${code.toLowerCase()}.png`;
                preview.alt = code;
                preview.style.display = 'inline-block';
            } else {
                preview.style.display = 'none';
            }
        }
        
        updateFlag(flagSelect.value);
        
        flagSelect.addEventListener('change', function() {
            preview.style.transform = 'scale(0.8) rotate(-5deg)';
            preview.style.opacity = '0';
            
            setTimeout(() => {
                updateFlag(this.value);
                preview.style.transform = 'scale(1) rotate(0deg)';
                preview.style.opacity = '1';
            }, 150);
        });
        
        preview.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.05)';
            this.style.boxShadow = '0 6px 16px rgba(0, 0, 0, 0.2)';
        });
        
        preview.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
            this.style.boxShadow = '0 4px 12px rgba(0, 0, 0, 0.15)';
        });
        
        const options = flagSelect.querySelectorAll('option');
        options.forEach(option => {
            if (option.value) {
                const code = option.value.toLowerCase();
                option.style.backgroundImage = `url(https://flagcdn.com/w20/${code}.png)`;
                option.style.backgroundRepeat = 'no-repeat';
                option.style.backgroundPosition = '8px center';
                option.style.paddingLeft = '36px';
                option.style.backgroundSize = '20px 15px';
            }
        });
        
        flagSelect.style.paddingLeft = '12px';
    }
    
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initFlagPreview);
    } else {
        initFlagPreview();
    }
})();
