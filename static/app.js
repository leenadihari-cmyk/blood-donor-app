// app.js - Frontend JavaScript Logic
const API_URL = 'http://localhost:5000';

// ============================================
// NAVIGATION FUNCTION
// ============================================
function show(sectionId) {
    // Hide all sections
    document.querySelectorAll('.container').forEach(sec => {
        sec.classList.remove('active');
    });
    // Show selected section
    document.getElementById(sectionId).classList.add('active');
    
    // Load data based on section
    if (sectionId === 'home') loadStats();
    if (sectionId === 'search') loadStats();
    if (sectionId === 'requests') loadRequests();
}

// ============================================
// LOAD STATISTICS
// ============================================
async function loadStats() {
    try {
        const response = await fetch(`${API_URL}/api/stats`);
        const result = await response.json();
        
        if (result.success) {
            document.getElementById('totalDonors').innerText = result.active;
            document.getElementById('totalRequests').innerText = result.requests;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// ============================================
// REGISTER DONOR
// ============================================
document.getElementById('registerForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        name: document.getElementById('regName').value,
        phone: document.getElementById('regPhone').value,
        blood_group: document.getElementById('regBloodGroup').value,
        location: document.getElementById('regLocation').value
    };

    try {
        const response = await fetch(`${API_URL}/api/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();
        
        if (result.success) {
            alert('✅ ' + result.message);
            document.getElementById('registerForm').reset();
            show('home');
            loadStats();
        } else {
            alert('❌ ' + result.message);
        }
    } catch (error) {
        alert('❌ Error registering donor');
        console.error(error);
    }
});

// ============================================
// SEARCH DONORS
// ============================================
document.getElementById('searchForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        blood_group: document.getElementById('searchBloodGroup').value,
        location: document.getElementById('searchLocation').value
    };

    try {
        const response = await fetch(`${API_URL}/api/search`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();
        
        if (result.success) {
            displaySearchResults(result.donors);
        }
    } catch (error) {
        console.error('Error searching:', error);
    }
});

function displaySearchResults(donors) {
    const resultsDiv = document.getElementById('searchResults');
    resultsDiv.innerHTML = '';
    
    if (donors.length === 0) {
        resultsDiv.innerHTML = '<p style="text-align:center; color:#666;">No donors found</p>';
        return;
    }
    
    donors.forEach(donor => {
        const card = document.createElement('div');
        card.className = 'donor-card';
        card.innerHTML = `
            <div>
                <h4><i class="fas fa-user"></i> ${donor.name}</h4>
                <p><i class="fas fa-tint"></i> <strong>${donor.blood_group}</strong> | 
                   <i class="fas fa-map-marker-alt"></i> ${donor.location}</p>
                <p style="font-size:0.85rem; color:#666;">
                    <i class="fas fa-star"></i> Trust Score: ${donor.donor_trust_score}% | 
                    <i class="fas fa-hand-holding-heart"></i> ${donor.total_donations} donations
                </p>
            </div>
            <div>
                <button class="btn-call" onclick="callDonor('${donor.phone}')">
                    <i class="fas fa-phone"></i> Call
                </button>
            </div>
        `;
        resultsDiv.appendChild(card);
    });
}

function callDonor(phone) {
    window.location.href = `tel:${phone}`;
}

// ============================================
// CREATE BLOOD REQUEST
// ============================================
document.getElementById('requestForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        patient_name: document.getElementById('reqPatientName').value,
        blood_group: document.getElementById('reqBloodGroup').value,
        units: document.getElementById('reqUnits').value,
        hospital: document.getElementById('reqHospital').value,
        urgency: document.getElementById('reqUrgency').value,
        requester_phone: document.getElementById('reqPhone').value
    };

    try {
        const response = await fetch(`${API_URL}/api/request`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();
        
        if (result.success) {
            alert(`✅ Request Created!\n\nMatched with ${result.matched} donors.\nThey will be notified immediately.`);
            document.getElementById('requestForm').reset();
            show('requests');
            loadRequests();
        } else {
            alert('❌ Error creating request');
        }
    } catch (error) {
        alert('❌ Error connecting to server');
        console.error(error);
    }
});

// ============================================
// LOAD ALL REQUESTS
// ============================================
async function loadRequests() {
    try {
        const response = await fetch(`${API_URL}/api/requests`);
        const result = await response.json();
        
        if (result.success) {
            displayRequests(result.requests);
        }
    } catch (error) {
        console.error('Error loading requests:', error);
    }
}

function displayRequests(requests) {
    const listDiv = document.getElementById('requestsList');
    listDiv.innerHTML = '';
    
    if (requests.length === 0) {
        listDiv.innerHTML = '<p style="text-align:center; color:#666;">No active requests</p>';
        return;
    }
    
    requests.forEach(req => {
        // Color code by urgency
        let urgencyColor = '#667eea';
        if (req.urgency === 'Critical') urgencyColor = '#e74c3c';
        if (req.urgency === 'Urgent') urgencyColor = '#f39c12';
        
        const card = document.createElement('div');
        card.className = 'request-card';
        card.innerHTML = `
            <div>
                <h4><i class="fas fa-user-injured"></i> ${req.patient_name}</h4>
                <p>
                    <span class="badge" style="background:${urgencyColor}">${req.urgency}</span>
                    <strong><i class="fas fa-tint"></i> ${req.blood_group}</strong>
                    | ${req.units} Unit(s)
                </p>
                <p style="font-size:0.9rem; color:#666;">
                    <i class="fas fa-hospital"></i> ${req.hospital}
                </p>
                <p style="font-size:0.8rem; color:#999;">
                    <i class="fas fa-clock"></i> ${req.created_at}
                </p>
            </div>
            <div style="text-align:right;">
                <p style="font-weight:bold; color:${req.status === 'Pending' ? '#e74c3c' : '#27ae60'}">
                    ${req.status}
                </p>
                <p style="font-size:0.8rem; color:#666;">
                    ${req.accepted_donors.length} accepted
                </p>
                <button class="btn-primary" style="padding:8px 16px; font-size:0.9rem; margin-top:5px;" 
                    onclick="acceptRequest(${req.id})">
                    <i class="fas fa-check"></i> I Can Donate
                </button>
            </div>
        `;
        listDiv.appendChild(card);
    });
}

// ============================================
// ACCEPT BLOOD REQUEST
// ============================================
async function acceptRequest(requestId) {
    // For demo, we use donor ID 1. In real app, get from logged-in user
    const donorId = 1;
    
    try {
        const response = await fetch(`${API_URL}/api/accept`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                request_id: requestId,
                donor_id: donorId
            })
        });

        const result = await response.json();
        
        if (result.success) {
            alert('✅ You have accepted the request!\n\nThe requester will be notified.');
            loadRequests();
        } else {
            alert('❌ Error accepting request');
        }
    } catch (error) {
        alert('❌ Error connecting to server');
        console.error(error);
    }
}

// ============================================
// INITIALIZE APP
// ============================================
document.addEventListener('DOMContentLoaded', () => {
    loadStats();
});