// API configuration
const API_BASE_URL = 'http://localhost:5000/api';

// Global state for uploaded signatures
let uploadedSignatureData = {
    register: null,
    verify: null
};

// Input Method Switching
function switchInputMethod(method) {
    if (method === 'draw') {
        document.getElementById('drawMethod').classList.remove('hidden');
        document.getElementById('uploadMethod').classList.add('hidden');
        const registerBtns = document.getElementById('register').querySelectorAll('.method-btn');
        if (registerBtns.length >= 2) {
            registerBtns[0].classList.add('active');
            registerBtns[1].classList.remove('active');
        }
        uploadedSignatureData.register = null;
    } else if (method === 'upload') {
        document.getElementById('drawMethod').classList.add('hidden');
        document.getElementById('uploadMethod').classList.remove('hidden');
        const registerBtns = document.getElementById('register').querySelectorAll('.method-btn');
        if (registerBtns.length >= 2) {
            registerBtns[0].classList.remove('active');
            registerBtns[1].classList.add('active');
        }
        signatureCanvas.clear();
    } else if (method === 'verifyDraw') {
        document.getElementById('verifyDrawMethod').classList.remove('hidden');
        document.getElementById('verifyUploadMethod').classList.add('hidden');
        const verifyBtns = document.getElementById('verify').querySelectorAll('.method-btn');
        if (verifyBtns.length >= 2) {
            verifyBtns[0].classList.add('active');
            verifyBtns[1].classList.remove('active');
        }
        uploadedSignatureData.verify = null;
    } else if (method === 'verifyUpload') {
        document.getElementById('verifyDrawMethod').classList.add('hidden');
        document.getElementById('verifyUploadMethod').classList.remove('hidden');
        const verifyBtns = document.getElementById('verify').querySelectorAll('.method-btn');
        if (verifyBtns.length >= 2) {
            verifyBtns[0].classList.remove('active');
            verifyBtns[1].classList.add('active');
        }
        verifyCanvas.clear();
    }
}

// Handle Signature File Upload
function handleSignatureUpload(event) {
    const file = event.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = function(e) {
        const imageData = e.target.result;
        uploadedSignatureData.register = imageData;
        
        const previewEl = document.getElementById('uploadPreview');
        const imgEl = document.getElementById('previewImage');
        imgEl.src = imageData;
        previewEl.classList.remove('hidden');
    };
    reader.readAsDataURL(file);
}

// Handle Verify File Upload
function handleVerifyUpload(event) {
    const file = event.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = function(e) {
        const imageData = e.target.result;
        uploadedSignatureData.verify = imageData;
        
        const previewEl = document.getElementById('verifyUploadPreview');
        const imgEl = document.getElementById('verifyPreviewImage');
        imgEl.src = imageData;
        previewEl.classList.remove('hidden');
    };
    reader.readAsDataURL(file);
}

// Clear Upload
function clearUpload(type) {
    if (type === 'signature') {
        uploadedSignatureData.register = null;
        document.getElementById('signatureUpload').value = '';
        document.getElementById('uploadPreview').classList.add('hidden');
    } else if (type === 'verify') {
        uploadedSignatureData.verify = null;
        document.getElementById('verifyUpload').value = '';
        document.getElementById('verifyUploadPreview').classList.add('hidden');
    }
}

// Utility functions
function showMessage(elementId, message, type) {
    const messageEl = document.getElementById(elementId);
    messageEl.textContent = message;
    messageEl.className = `message ${type}`;
}

function showSection(sectionId) {
    // Hide all sections
    document.querySelectorAll('.content-section').forEach(section => {
        section.classList.add('hidden');
    });

    // Show selected section
    const selectedSection = document.getElementById(sectionId);
    if (selectedSection) {
        selectedSection.classList.remove('hidden');
    }
}

// Register Signature
document.getElementById('registerForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const username = document.getElementById('username').value;
    const email = document.getElementById('email').value;
    
    let signatureImage = null;
    let metadata = {};

    // Check if using uploaded image
    if (uploadedSignatureData.register) {
        signatureImage = uploadedSignatureData.register;
        metadata = { source: 'uploaded' };
    } else {
        // Using canvas drawing
        const signatureData = signatureCanvas.getSignatureData();
        if (signatureData.pathCount === 0) {
            showMessage('registerMessage', 'Please draw your signature or upload an image', 'error');
            return;
        }
        signatureImage = signatureData.image;
        metadata = {
            bounding_box: signatureData.boundingBox,
            path_count: signatureData.pathCount,
            source: 'drawn'
        };
    }

    if (!username || !email) {
        showMessage('registerMessage', 'Please fill in all fields', 'error');
        return;
    }

    if (!signatureImage) {
        showMessage('registerMessage', 'Please draw your signature or upload an image', 'error');
        return;
    }

    showMessage('registerMessage', 'Registering signature...', 'info');

    try {
        const response = await fetch(`${API_BASE_URL}/register-signature`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                username,
                email,
                signature_image: signatureImage,
                metadata: metadata
            })
        });

        const data = await response.json();

        if (response.ok) {
            showMessage('registerMessage', `Signature registered successfully! Blockchain Hash: ${data.blockchain_hash}`, 'success');
            signatureCanvas.clear();
            uploadedSignatureData.register = null;
            document.getElementById('registerForm').reset();
            document.getElementById('uploadPreview').classList.add('hidden');
            document.getElementById('signatureUpload').value = '';
        } else {
            showMessage('registerMessage', `Error: ${data.message}`, 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('registerMessage', 'Failed to register signature. Please try again.', 'error');
    }
});

// Verify Signature
document.getElementById('verifyForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const username = document.getElementById('verifyUsername').value;
    
    let signatureImage = null;
    let metadata = {};

    // Check if using uploaded image
    if (uploadedSignatureData.verify) {
        signatureImage = uploadedSignatureData.verify;
        metadata = { source: 'uploaded' };
    } else {
        // Using canvas drawing
        const signatureData = verifyCanvas.getSignatureData();
        if (signatureData.pathCount === 0) {
            showMessage('verifyMessage', 'Please draw your signature or upload an image', 'error');
            return;
        }
        signatureImage = signatureData.image;
        metadata = {
            bounding_box: signatureData.boundingBox,
            path_count: signatureData.pathCount,
            source: 'drawn'
        };
    }

    if (!username) {
        showMessage('verifyMessage', 'Please enter username', 'error');
        return;
    }

    if (!signatureImage) {
        showMessage('verifyMessage', 'Please draw your signature or upload an image', 'error');
        return;
    }

    showMessage('verifyMessage', 'Verifying signature...', 'info');

    try {
        const response = await fetch(`${API_BASE_URL}/verify-signature`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                username,
                signature_image: signatureImage,
                metadata: metadata
            })
        });

        const data = await response.json();

        if (response.ok) {
            displayVerificationResult(data);
            showMessage('verifyMessage', 'Signature verification complete!', 'success');
            verifyCanvas.clear();
            uploadedSignatureData.verify = null;
            document.getElementById('verifyUploadPreview').classList.add('hidden');
            document.getElementById('verifyUpload').value = '';
        } else {
            showMessage('verifyMessage', `Error: ${data.message}`, 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('verifyMessage', 'Failed to verify signature. Please try again.', 'error');
    }
});

function displayVerificationResult(data) {
    const resultContainer = document.getElementById('verificationResult');
    const statusEl = document.getElementById('resultStatus');
    const confidenceEl = document.getElementById('resultConfidence');
    const txHashEl = document.getElementById('txHash');

    statusEl.textContent = data.status;
    statusEl.className = data.status === 'Genuine' ? 'status-genuine' : 'status-forged';
    
    confidenceEl.textContent = `${(data.confidence * 100).toFixed(2)}%`;
    txHashEl.textContent = data.transaction_hash || 'N/A';

    resultContainer.classList.remove('hidden');
}

// Load Verification History
async function loadHistory() {
    const username = document.getElementById('historyUsername').value;

    if (!username) {
        alert('Please enter a username');
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/history/${username}`);
        const data = await response.json();

        const historyResults = document.getElementById('historyResults');
        historyResults.innerHTML = '';

        if (data.history && data.history.length > 0) {
            data.history.forEach(record => {
                const item = createHistoryItem(record);
                historyResults.appendChild(item);
            });
        } else {
            historyResults.innerHTML = '<p>No verification history found</p>';
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to load history');
    }
}

function createHistoryItem(record) {
    const item = document.createElement('div');
    item.className = `history-item ${record.status === 'Genuine' ? 'success' : 'failed'}`;
    
    item.innerHTML = `
        <div class="item-header">
            <h4>Verification #${record.id}</h4>
            <span class="item-status ${record.status === 'Genuine' ? 'status-genuine' : 'status-forged'}">
                ${record.status}
            </span>
        </div>
        <div class="item-details">
            <p><strong>Date:</strong> ${new Date(record.timestamp).toLocaleString()}</p>
            <p><strong>Confidence:</strong> ${(record.confidence * 100).toFixed(2)}%</p>
            <p><strong>Hash:</strong> ${record.blockchain_hash}</p>
        </div>
    `;

    return item;
}

// Load Blockchain Records
async function loadBlockchainRecords() {
    const username = document.getElementById('blockchainUsername').value;

    if (!username) {
        alert('Please enter a username');
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/blockchain/records/${username}`);
        const data = await response.json();

        const blockchainResults = document.getElementById('blockchainResults');
        blockchainResults.innerHTML = '';

        if (data.records && data.records.length > 0) {
            data.records.forEach(record => {
                const item = createBlockchainItem(record);
                blockchainResults.appendChild(item);
            });
        } else {
            blockchainResults.innerHTML = '<p>No blockchain records found</p>';
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to load blockchain records');
    }
}

function createBlockchainItem(record) {
    const item = document.createElement('div');
    item.className = 'blockchain-item';
    
    item.innerHTML = `
        <div class="item-header">
            <h4>Block #${record.block_number}</h4>
            <span class="item-status ${record.status === 'Genuine' ? 'status-genuine' : 'status-forged'}">
                ${record.status}
            </span>
        </div>
        <div class="item-details">
            <p><strong>Transaction Hash:</strong> ${record.tx_hash}</p>
            <p><strong>Block Hash:</strong> ${record.block_hash}</p>
            <p><strong>Timestamp:</strong> ${new Date(record.timestamp * 1000).toLocaleString()}</p>
            <p><strong>Data Hash:</strong> ${record.data_hash}</p>
            <p><strong>Verified By:</strong> ${record.verified_by}</p>
        </div>
    `;

    return item;
}
