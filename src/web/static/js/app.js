/**
 * PDF 轉 PPTX Web UI - 前端邏輯
 */

// DOM 元素
const dropzone = document.getElementById('dropzone');
const fileInput = document.getElementById('fileInput');
const uploadSection = document.getElementById('uploadSection');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');
const fileSize = document.getElementById('fileSize');
const removeFile = document.getElementById('removeFile');
const settingsSection = document.getElementById('settingsSection');
const modeSelect = document.getElementById('modeSelect');
const dpiRange = document.getElementById('dpiRange');
const dpiValue = document.getElementById('dpiValue');
const qualityRange = document.getElementById('qualityRange');
const qualityValue = document.getElementById('qualityValue');
const convertBtn = document.getElementById('convertBtn');
const progressSection = document.getElementById('progressSection');
const progressText = document.getElementById('progressText');
const progressFill = document.getElementById('progressFill');
const completeSection = document.getElementById('completeSection');
const newConvert = document.getElementById('newConvert');
const errorSection = document.getElementById('errorSection');
const errorMessage = document.getElementById('errorMessage');
const retryBtn = document.getElementById('retryBtn');

// 狀態
let selectedFile = null;

// 工具函式
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

function showSection(section) {
    // 隱藏所有動態區域
    uploadSection.hidden = true;
    fileInfo.hidden = true;
    settingsSection.hidden = true;
    progressSection.hidden = true;
    completeSection.hidden = true;
    errorSection.hidden = true;

    // 顯示指定區域
    if (section === 'upload') {
        uploadSection.hidden = false;
    } else if (section === 'settings') {
        fileInfo.hidden = false;
        settingsSection.hidden = false;
    } else if (section === 'progress') {
        progressSection.hidden = false;
    } else if (section === 'complete') {
        completeSection.hidden = false;
    } else if (section === 'error') {
        errorSection.hidden = false;
    }
}

function handleFile(file) {
    // 驗證檔案類型
    if (!file.name.toLowerCase().endsWith('.pdf')) {
        showError('僅支援 PDF 檔案');
        return;
    }

    // 驗證檔案大小 (50MB)
    if (file.size > 50 * 1024 * 1024) {
        showError('檔案大小超過 50 MB 限制');
        return;
    }

    selectedFile = file;
    fileName.textContent = file.name;
    fileSize.textContent = formatFileSize(file.size);
    showSection('settings');
}

function showError(message) {
    errorMessage.textContent = message;
    showSection('error');
}

function resetState() {
    selectedFile = null;
    fileInput.value = '';
    dpiRange.value = 200;
    dpiValue.textContent = '200';
    qualityRange.value = 95;
    qualityValue.textContent = '95';
    modeSelect.value = 'single';
    progressFill.style.width = '0%';
    showSection('upload');
}

// 事件監聽器

// 拖放功能
dropzone.addEventListener('click', () => fileInput.click());

dropzone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropzone.classList.add('dragover');
});

dropzone.addEventListener('dragleave', () => {
    dropzone.classList.remove('dragover');
});

dropzone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropzone.classList.remove('dragover');

    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFile(files[0]);
    }
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFile(e.target.files[0]);
    }
});

// 移除檔案
removeFile.addEventListener('click', resetState);

// 滑桿更新
dpiRange.addEventListener('input', (e) => {
    dpiValue.textContent = e.target.value;
});

qualityRange.addEventListener('input', (e) => {
    qualityValue.textContent = e.target.value;
});

// 轉換
convertBtn.addEventListener('click', async () => {
    if (!selectedFile) return;

    const mode = modeSelect.value;
    const dpi = dpiRange.value;
    const quality = qualityRange.value;

    // 顯示進度
    showSection('progress');
    progressText.textContent = '正在上傳檔案...';
    progressFill.style.width = '20%';

    try {
        const formData = new FormData();
        formData.append('file', selectedFile);
        formData.append('dpi', dpi);
        formData.append('quality', quality);

        const endpoint = mode === 'split' ? '/api/convert-split' : '/api/convert';

        progressText.textContent = '正在轉換中...';
        progressFill.style.width = '50%';

        const response = await fetch(endpoint, {
            method: 'POST',
            body: formData
        });

        progressFill.style.width = '90%';

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || '轉換失敗');
        }

        // 下載檔案
        progressText.textContent = '正在下載...';
        progressFill.style.width = '100%';

        const blob = await response.blob();
        const contentDisposition = response.headers.get('Content-Disposition');
        let downloadName = mode === 'split' ? 'converted_pages.zip' : 'converted.pptx';

        if (contentDisposition) {
            const match = contentDisposition.match(/filename[^;=\n]*=((['"]).*?\2|[^;\n]*)/);
            if (match && match[1]) {
                downloadName = match[1].replace(/['"]/g, '');
            }
        }

        // 觸發下載
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = downloadName;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);

        // 顯示完成
        showSection('complete');

    } catch (error) {
        showError(error.message);
    }
});

// 重試
retryBtn.addEventListener('click', () => {
    if (selectedFile) {
        showSection('settings');
    } else {
        resetState();
    }
});

// 轉換另一個檔案
newConvert.addEventListener('click', resetState);

// 初始化
showSection('upload');
